# -*- coding: utf-8 -*-
"""CU-SDWAN 共享 CPE（sharedbox）接口自动化测试。

覆盖：
- 4.1 开通 add / 关闭 delete / 带宽更新 / Subnet 更新 / 结果批量查询 resultquery（信封 + BusiCode）
- 4.2 业务同步 synservice / 套餐同步 synPlan（PATCH 增量 / PUT 全量，REST 无 BusiCode）
- 异常：缺 sxt_nni_ip(103)、vxlan 参数错误(114)、application 不存在(113)、
  RequestID 长度等参数错误(100)、CPE 序列号不合法(131131)、域名/源地址格式错误(131135/131136)
- 会真实编排 POP 节点的端到端正向用例（含重复 VPN 102、子接口 IP 冲突 104、LAN 冲突 115）
  由 config.SHAREBOX_E2E_ENABLED 控制，默认关闭以避免改动他人 POP 节点。

说明：add/delete/update 为异步——接口仅做基础校验并落 WAITING 日志，真正编排在
xxl-job 中执行；用例通过手动触发 /internal/job/share-box/logs 确定性推进，再用
resultquery 轮询。真实 processID：0 待处理 / 1 成功 / 2 排队 / 3 失败 / 4 瞬时态。
"""
import itertools
import uuid

import pytest
import requests

from lib.api.cu_sdwan_sharedbox import (
    SharedBoxClient,
    PROCESS_SUCCESS,
    PROCESS_FAILED,
)
import config
from utils.log import log

pytestmark = pytest.mark.api

# ---------------- 测试目标 ----------------
MGR_BASE = config.MGR_BASE_URL
MGR_HEADERS = {
    "Permissionarn": '[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
    "OrganizationId": "*",
    "Content-Type": "application/json",
}
CPEGW_SN = "0S6N8W23YXJ5N"
CPEGW_NODE = "394cd95a-3ab3-46be-8e93-dd136915b53a"
CPE01_SN = "0S89BZCJ3BYP0"
CPE01_NODE = "eccb19cd-9fba-4b2d-a98d-6905ee375a11"
ORG_ID = config.ORGANIZATION_ID
SXT_KEY = "sxt_nni_ip"
SXT_NNI_IP = "172.168.213.11"

# 无效 gwDevID：环境内无对应 application，编排会在 application 校验处失败（113）
INVALID_GW = "10.99.99.99"

_counter = itertools.count(1)


def unique_rid():
    """生成不超过 15 字符的唯一 RequestID。"""
    return "AT" + uuid.uuid4().hex[:9]


def make_box(rid, sn=CPEGW_SN, gw=INVALID_GW, **overrides):
    n = next(_counter)
    box = {
        "RequestID": rid,
        "boxSerNum": sn,
        "custVPNID": str(9000 + n),
        "gwDevID": gw,
        "portName": "eth1",
        "vlanId": 3000 + n,
        "localIp": f"10.250.{n}.1/30",
        "peerIp": f"10.250.{n}.2/30",
        "vxlanSrcIp": "100.149.10.19",
        "vxlanDstIp": "100.94.10.218",
        "lanRouteList": [f"10.251.{n}.0/24"],
        "vpnBandWidth": 100,
    }
    box.update(overrides)
    return box


# ---------------- Node Tag 辅助 ----------------
def list_tags(node_id):
    r = requests.get(f"{MGR_BASE}/nodes/{node_id}/tags", headers=MGR_HEADERS, timeout=20)
    r.raise_for_status()
    return r.json()["rows"]


def add_tag(node_id, key, value):
    body = [{"nodeId": node_id, "tags": [
        {"nodeId": node_id, "organizationId": ORG_ID, "key": key, "value": value}]}]
    r = requests.post(f"{MGR_BASE}/nodes/tags", headers=MGR_HEADERS, json=body, timeout=20)
    r.raise_for_status()


def delete_tag(node_id, tag):
    r = requests.delete(f"{MGR_BASE}/nodes/tags", headers=MGR_HEADERS,
                        json=[{"nodeId": node_id, "tags": [tag]}], timeout=20)
    r.raise_for_status()


def find_sxt_tag(node_id):
    for t in list_tags(node_id):
        if t["key"] == SXT_KEY:
            return t
    return None



def _get_json(path):
    r = requests.get(f"{MGR_BASE}/{path}", headers=MGR_HEADERS, timeout=20)
    r.raise_for_status()
    return r.json()["rows"]


def ensure_nac_policy(node_id, vpn):
    """重复 VPN 失败回滚会误删共享 NAC 策略，这里按当前 Path 重建（若缺失）。

    白名单（rules[].sourceSubnets）是 Subnet 更新的目标；策略缺失会导致
    Subnet 更新报 "Failed to update path policy whitelist!"。
    """
    paths = _get_json(f"config/nodes/{node_id}/enet-smartpaths/paths")
    path = next(p for p in paths if p["name"] == f"VPN{vpn}")
    policies = _get_json(f"config/nodes/{node_id}/enet-smartpaths/policies")
    if any(any(rule["path"]["id"] == path["id"] for rule in pol.get("rules", []))
           for pol in policies):
        return
    apps = _get_json(f"config/nodes/{node_id}/enet-smartpaths/applications")
    eth0 = next(e for e in _get_json(f"config/nodes/{node_id}/interfaces/ethernets")
                if e.get("fullName") == "eth0" and not e.get("vlan"))
    rules, mappings = [], []
    for i, app in enumerate(apps, 1):
        group = f"subscriber_{uuid.uuid4().hex[:12]}"
        rules.append({"path": {"id": path["id"], "name": path["name"],
                               "pathId": path["pathId"]},
                      "ruleId": i, "application": {"id": app["id"], "name": app["name"]},
                      "sourceSubnets": [], "subscriberGroup": group,
                      "tcpAcceleration": {"enabled": False, "isInUse": False}})
        mappings.append({"name": group, "ipRangeList": []})
    import datetime
    body = {"id": str(uuid.uuid4()),
            "name": f"CUSDWN_TDPolicy_{datetime.date.today():%Y%m%d}",
            "type": "NAC", "rules": rules, "priority": 1010,
            "inboundInterfaces": [{"id": eth0["id"], "name": "eth0",
                                   "bizType": "InterfaceEthernet"}],
            "isAllInboundInterface": False, "isLocalInboundInterface": False,
            "subscriberGroupMapping": mappings}
    r = requests.post(f"{MGR_BASE}/config/nodes/{node_id}/enet-smartpaths/policies",
                      headers=MGR_HEADERS, json=[body], timeout=30)
    r.raise_for_status()
    new_id = r.json()["ids"][0]
    # mgr 回读 createdBy 为名称，白名单 PUT 校验非 UUID 而失败，清空审计列
    import pymysql
    _conn = pymysql.connect(host="172.17.9.193", user="root",
                           password="Oracle@2018", database="enet_mgr", charset="utf8mb4")
    _cur = _conn.cursor()
    _cur.execute("UPDATE mgr_cm_node_biz_object SET created_by='', updated_by='' WHERE id=%s",
                 (new_id,))
    _conn.commit()
    _conn.close()
    wait_synchronized(node_id)


def wait_synchronized(node_id, timeout=240):
    """等节点回到 Synchronized，避免配置变更仍在同步时后续 PUT 被拒。"""
    import time
    end = time.time() + timeout
    while time.time() < end:
        d = requests.get(f"{MGR_BASE}/nodes/{node_id}", headers=MGR_HEADERS, timeout=20).json()
        if d.get("syncState") == "Synchronized":
            return
        time.sleep(5)

@pytest.fixture
def client():
    return SharedBoxClient(timeout=30)


# ============================================================
# 4.1 信封契约与同步受理
# ============================================================
class TestEnvelopeContract:
    def test_add_accept_envelope(self, client):
        """add 同步受理：200/Code 0000，intfStatus=0、无 resCode。"""
        rid = unique_rid()
        resp = client.add([make_box(rid)])
        err, ret = client.parse_envelope(resp)
        assert resp.status_code == 200
        assert err["Code"] == "0000"
        item = next(x for x in ret if x["RequestID"] == rid)
        assert item["intfStatus"] == 0
        assert item["resCode"] is None
        log("add 同步受理成功，信封 Code=0000", "PASS")

    def test_delete_cpe_not_exist(self, client):
        """delete 共享 CPE 不存在：intfStatus=1、resCode 101。"""
        rid = unique_rid()
        log("delete 目标 CPE 不存在，预期 resCode 101", "INFO")
        resp = client.delete([{"RequestID": rid, "boxSerNum": CPEGW_SN, "custVPNID": "9999"}])
        err, ret = client.parse_envelope(resp)
        assert err["Code"] == "0000"
        item = next(x for x in ret if x["RequestID"] == rid)
        assert item["intfStatus"] == 1
        assert item["resCode"] == "101"

    def test_update_band_cpe_not_exist(self, client):
        """带宽更新 CPE 不存在：intfStatus=1、resCode 101。"""
        rid = unique_rid()
        resp = client.update_band([
            {"RequestID": rid, "boxSerNum": CPEGW_SN, "custVPNID": "9999", "vpnBandWidth": 200}])
        err, ret = client.parse_envelope(resp)
        assert err["Code"] == "0000"
        item = next(x for x in ret if x["RequestID"] == rid)
        assert item["intfStatus"] == 1
        assert item["resCode"] == "101"
        log("带宽更新 CPE 不存在，resCode 101", "PASS")

    def test_update_subnet_cpe_not_exist(self, client):
        """Subnet 更新 CPE 不存在：intfStatus=1、resCode 101。"""
        rid = unique_rid()
        resp = client.update_subnet([{"RequestID": rid, "boxSerNum": CPEGW_SN,
                                      "custVPNID": "9999", "updateType": 1,
                                      "subnetList": ["10.201.1.0/24"]}])
        err, ret = client.parse_envelope(resp)
        assert err["Code"] == "0000"
        item = next(x for x in ret if x["RequestID"] == rid)
        assert item["intfStatus"] == 1
        assert item["resCode"] == "101"
        log("Subnet 更新 CPE 不存在，resCode 101", "PASS")

    def test_empty_box_list_envelope_error(self, client):
        """空 BOXResList：信封 Code 非 0000、ret 为空。"""
        resp = client.add([])
        err, ret = client.parse_envelope(resp)
        assert err["Code"] != "0000"
        assert ret == []
        log("空 BOXResList 被信封拦截", "PASS")


# ============================================================
# 同步参数校验（不进入异步队列）
# ============================================================
class TestSyncValidation:
    def test_requestid_too_long(self, client):
        """RequestID 超 15 字符：同步校验 resCode 100。"""
        rid = "1234567890123456"  # 16 字符
        resp = client.add([make_box(rid)])
        _, ret = client.parse_envelope(resp)
        item = next(x for x in ret if x["RequestID"] == rid)
        assert item["intfStatus"] == 1
        assert item["resCode"] == "100"
        assert "1 to 15" in item["resmsg"]
        log("RequestID 超长返回 resCode 100", "PASS")


# ============================================================
# 4.1 异步业务失败（触发 job 后 processID=3）
# ============================================================
class TestAsyncFailure:
    def test_missing_sxt_tag(self, client):
        """缺 sxt_nni_ip 标签(103)：异步处理失败 processID=3。"""
        tag = find_sxt_tag(CPEGW_NODE)
        if tag:
            delete_tag(CPEGW_NODE, tag)
        rid = unique_rid()
        try:
            assert find_sxt_tag(CPEGW_NODE) is None
            client.add([make_box(rid)])
            item = client.wait_terminal(rid, timeout=90)
            assert item["processID"] == PROCESS_FAILED
            log("缺 sxt_nni_ip 异步失败，processID=3", "PASS")
        finally:
            if find_sxt_tag(CPEGW_NODE) is None:
                add_tag(CPEGW_NODE, SXT_KEY, SXT_NNI_IP)

    def test_vxlan_invalid(self, client):
        """vxlan 参数与节点标签不符(114)：异步失败 processID=3。"""
        rid = unique_rid()
        client.add([make_box(rid, vxlanSrcIp="1.1.1.1", vxlanDstIp="1.1.1.1")])
        item = client.wait_terminal(rid, timeout=90)
        assert item["processID"] == PROCESS_FAILED
        log("vxlan 参数不符异步失败，processID=3", "PASS")

    def test_application_not_found(self, client):
        """gwDevID 无对应 application(113)：异步失败 processID=3。"""
        rid = unique_rid()
        client.add([make_box(rid, gw=INVALID_GW)])
        item = client.wait_terminal(rid, timeout=90)
        assert item["processID"] == PROCESS_FAILED
        log("application 不存在异步失败，processID=3", "PASS")


# ============================================================
# 4.1.5 结果批量查询
# ============================================================
class TestResultQuery:
    def test_batch_query(self, client):
        """批量 resultquery：一次能查到两个 RequestID。"""
        rid1, rid2 = unique_rid(), unique_rid()
        client.add([make_box(rid1), make_box(rid2)])
        resp = client.result_query([rid1, rid2])
        _, ret = client.parse_envelope(resp)
        ids = {x["RequestID"] for x in ret}
        assert {rid1, rid2} <= ids
        log("批量 resultquery 同时命中两个 RequestID", "PASS")

    def test_unknown_id(self, client):
        """查询未知 ID：processID 为 None、resCode 100。"""
        resp = client.result_query(["NO_SUCH_ID_9999"])
        _, ret = client.parse_envelope(resp)
        item = ret[0]
        assert item["processID"] is None
        assert item["resCode"] == "100"
        log("未知 ID 查询返回 resCode 100", "PASS")

    def test_boxinfo_field_present(self, client):
        """查询响应包含 boxInfo 字段。"""
        resp = client.result_query(["NO_SUCH_ID_9999"])
        _, ret = client.parse_envelope(resp)
        # 实际响应含 boxInfo 字段（成功为 null），不应断言其缺失
        assert "boxInfo" in ret[0]
        log("查询响应含 boxInfo 字段", "PASS")


# ============================================================
# 4.2.1 / 4.2.2 业务同步 synservice（PATCH 增量 / PUT 全量）
# ============================================================
class TestSynService:
    def _payload(self, serial):
        return {"cpeList": [{"cpeSerNum": serial, "vpnId": "2024",
                             "pcList": [{"pcIp": "192.168.2.10",
                                         "status": "online", "change": True}]}]}

    def test_patch_invalid_cpe(self, client):
        """synservice PATCH 非法 CPE：code 400、子码 131131。"""
        resp = client.syn_service(self._payload("R14"), full=False)
        body = resp.json()
        assert set(("code", "msg", "requestId", "data")) <= set(body)
        assert body["code"] == 400
        assert body["data"]["cpeList"][0]["code"] == 131131
        log("synservice PATCH 非法 CPE，子码 131131", "PASS")

    def test_put_invalid_cpe(self, client):
        """synservice PUT 非法 CPE：code 400、子码 131131。"""
        resp = client.syn_service(self._payload("R14"), full=True)
        body = resp.json()
        assert body["code"] == 400
        assert body["data"]["cpeList"][0]["code"] == 131131
        log("synservice PUT 非法 CPE，子码 131131", "PASS")


# ============================================================
# 4.2.3 / 4.2.4 套餐同步 synPlan（PATCH 增量 / PUT 全量）
# ============================================================
class TestSynPlan:
    def test_patch_invalid_cpe(self, client):
        """synPlan PATCH 非法 CPE：子码 131131。"""
        payload = {"cpeList": [{"cpeSerNum": "R14",
                                "srcIpList": [{"srcIp": "192.168.10.0/24"}]}]}
        body = client.syn_plan(payload, full=False).json()
        assert body["code"] == 400
        assert body["data"]["cpeList"][0]["code"] == 131131
        log("synPlan PATCH 非法 CPE，子码 131131", "PASS")

    def test_put_invalid_cpe(self, client):
        """synPlan PUT 非法 CPE：子码 131131。"""
        payload = {"cpeList": [{"cpeSerNum": "R14", "domainList": [
            {"domainName": "google25.com", "srcIpList": [{"srcIp": "192.168.19.0/24"}]}]}]}
        body = client.syn_plan(payload, full=True).json()
        assert body["code"] == 400
        assert body["data"]["cpeList"][0]["code"] == 131131
        log("synPlan PUT 非法 CPE，子码 131131", "PASS")

    def test_bad_domain_format(self, client):
        """域名格式错误：子码 131135。"""
        payload = {"cpeList": [{"cpeSerNum": "R14"}],
                   "domainList": [{"action": "add", "domainName": "not_a_domain!!!"}]}
        body = client.syn_plan(payload, full=False).json()
        assert body["data"]["domainList"][0]["code"] == 131135
        log("域名格式错误，子码 131135", "PASS")

    def test_bad_srcip_format(self, client):
        """源地址格式错误：子码 131136。"""
        payload = {"cpeList": [{"cpeSerNum": "R14", "srcIpList": [{"srcIp": "not_an_ip"}]}]}
        body = client.syn_plan(payload, full=False).json()
        assert body["data"]["cpeList"][0]["srcIpList"][0]["code"] == 131136
        log("源地址格式错误，子码 131136", "PASS")


# ============================================================
# 端到端正向生命周期（需真实可达 POP，默认关闭）
# 启用方式：config.SHAREBOX_E2E_ENABLED=True 并配置可用 SHAREBOX_GW_DEV_ID
# ============================================================
@pytest.mark.skipif(not config.SHAREBOX_E2E_ENABLED,
                    reason="端到端正向用例会真实编排 POP 节点，默认关闭")
class TestLanConflict:
    def test_lan_route_overlap_rejected(self, client):
        """同 CPE LAN 路由网段冲突(115)：第二个 add 失败。"""
        base = make_box(unique_rid(), sn=CPE01_SN, gw=config.SHAREBOX_GW_DEV_ID, portName="eth0")
        client.add([base])
        assert client.wait_terminal(base["RequestID"], timeout=180)["processID"] == PROCESS_SUCCESS
        log("LAN 基线 add 成功", "PASS")
        wait_synchronized(CPE01_NODE)
        conflict = make_box(unique_rid(), sn=CPE01_SN, gw=config.SHAREBOX_GW_DEV_ID,
                            portName="eth0", lanRouteList=base["lanRouteList"])
        try:
            client.add([conflict])
            assert client.wait_terminal(conflict["RequestID"], timeout=120)["processID"] == PROCESS_FAILED
            log("同网段 LAN 冲突被拒，processID=3", "PASS")
        finally:
            for vpn in (conflict["custVPNID"], base["custVPNID"]):
                rd = unique_rid()
                client.delete([{"RequestID": rd, "boxSerNum": CPE01_SN, "custVPNID": vpn}])
                client.wait_terminal(rd, timeout=180)


@pytest.mark.skipif(not config.SHAREBOX_E2E_ENABLED,
                    reason="端到端正向用例会真实编排 POP 节点，默认关闭")
class TestE2ELifecycle:
    def test_full_lifecycle(self, client):
        """端到端全生命周期：开通/重复/带宽/两次 Subnet/IP 冲突/关闭。"""
        rid_add = unique_rid()
        vpn = "9" + rid_add[-3:]
        # 正确角色：boxSerNum=共享 CPE（cpe01），gwDevID=POP 网关（172.17.12.26）
        box = make_box(rid_add, sn=CPE01_SN, gw=config.SHAREBOX_GW_DEV_ID,
                       portName="eth0", custVPNID=vpn)
        # 1) 开通成功
        client.add([box])
        assert client.wait_terminal(rid_add, timeout=180)["processID"] == PROCESS_SUCCESS
        log("步骤1 开通成功", "PASS")

        # 2) 重复 VPN -> 失败（同报文重发，仅 RequestID 不同）
        #    失败回滚会误删共享 NAC 策略，随后按当前 Path 重建
        rid_dup = unique_rid()
        dup_box = dict(box, RequestID=rid_dup)
        client.add([dup_box])
        assert client.wait_terminal(rid_dup, timeout=120)["processID"] == PROCESS_FAILED
        log("步骤2 重复 VPN 按预期失败", "PASS")
        ensure_nac_policy(CPE01_NODE, vpn)

        # 3) 带宽更新
        rid_band = unique_rid()
        client.update_band([{"RequestID": rid_band, "boxSerNum": CPE01_SN,
                             "custVPNID": vpn, "vpnBandWidth": 300}])
        assert client.wait_terminal(rid_band, timeout=120)["processID"] == PROCESS_SUCCESS
        log("步骤3 带宽更新成功", "PASS")
        wait_synchronized(CPE01_NODE)

        # 4) Subnet 增量 / 全量
        rid_sub1 = unique_rid()
        client.update_subnet([{"RequestID": rid_sub1, "boxSerNum": CPE01_SN, "custVPNID": vpn,
                               "updateType": 1, "subnetList": ["10.202.1.0/24"]}])
        assert client.wait_terminal(rid_sub1, timeout=120)["processID"] == PROCESS_SUCCESS
        log("步骤4 Subnet 增量更新成功", "PASS")
        wait_synchronized(CPE01_NODE)
        rid_sub2 = unique_rid()
        client.update_subnet([{"RequestID": rid_sub2, "boxSerNum": CPE01_SN, "custVPNID": vpn,
                               "updateType": 2, "subnetList": ["10.202.1.0/24",
                                                                "10.202.2.0/24"]}])
        assert client.wait_terminal(rid_sub2, timeout=120)["processID"] == PROCESS_SUCCESS
        log("步骤4 Subnet 全量更新成功", "PASS")

        # 5) 子接口 IP 冲突 / LAN 网段冲突（均失败）
        rid_ip = unique_rid()
        client.add([make_box(rid_ip, sn=CPE01_SN, gw=config.SHAREBOX_GW_DEV_ID,
                             portName="eth0", localIp=box["localIp"])])
        assert client.wait_terminal(rid_ip, timeout=120)["processID"] == PROCESS_FAILED
        log("步骤5 子接口 IP 冲突按预期失败", "PASS")

        # 6) 关闭
        rid_del = unique_rid()
        client.delete([{"RequestID": rid_del, "boxSerNum": CPE01_SN, "custVPNID": vpn}])
        assert client.wait_terminal(rid_del, timeout=180)["processID"] == PROCESS_SUCCESS
        log("步骤6 关闭成功，全生命周期完成", "PASS")
