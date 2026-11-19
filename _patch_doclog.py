# -*- coding: utf-8 -*-
import io
P=r'D:/cbc/enet-v2-internal-supporting-tools/automate_test/tests/api/test_sharedbox.py'
s=io.open(P,encoding='utf-8').read()
R=[]
# import
R.append(("import config\n\npytestmark = pytest.mark.api",
          "import config\nfrom utils.log import log\n\npytestmark = pytest.mark.api"))
# 1
R.append(('    def test_add_accept_envelope(self, client):\n        rid = unique_rid()',
 '    def test_add_accept_envelope(self, client):\n        """add 同步受理：200/Code 0000，intfStatus=0、无 resCode。"""\n        rid = unique_rid()'))
R.append(('        assert item["intfStatus"] == 0\n        assert item["resCode"] is None\n',
 '        assert item["intfStatus"] == 0\n        assert item["resCode"] is None\n        log("add 同步受理成功，信封 Code=0000", "PASS")\n'))
# 2
R.append(('    def test_delete_cpe_not_exist(self, client):\n        rid = unique_rid()',
 '    def test_delete_cpe_not_exist(self, client):\n        """delete 共享 CPE 不存在：intfStatus=1、resCode 101。"""\n        rid = unique_rid()'))
R.append(('        resp = client.delete([{"RequestID": rid, "boxSerNum": CPEGW_SN, "custVPNID": "9999"}])',
 '        log("delete 目标 CPE 不存在，预期 resCode 101", "INFO")\n        resp = client.delete([{"RequestID": rid, "boxSerNum": CPEGW_SN, "custVPNID": "9999"}])'))
# 3
R.append(('    def test_update_band_cpe_not_exist(self, client):\n        rid = unique_rid()',
 '    def test_update_band_cpe_not_exist(self, client):\n        """带宽更新 CPE 不存在：intfStatus=1、resCode 101。"""\n        rid = unique_rid()'))
R.append(('        assert item["intfStatus"] == 1\n        assert item["resCode"] == "101"\n\n    def test_update_subnet_cpe_not_exist',
 '        assert item["intfStatus"] == 1\n        assert item["resCode"] == "101"\n        log("带宽更新 CPE 不存在，resCode 101", "PASS")\n\n    def test_update_subnet_cpe_not_exist'))
# 4
R.append(('    def test_update_subnet_cpe_not_exist(self, client):\n        rid = unique_rid()',
 '    def test_update_subnet_cpe_not_exist(self, client):\n        """Subnet 更新 CPE 不存在：intfStatus=1、resCode 101。"""\n        rid = unique_rid()'))
R.append(('        item = next(x for x in ret if x["RequestID"] == rid)\n        assert item["intfStatus"] == 1\n        assert item["resCode"] == "101"\n\n    def test_empty_box_list_envelope_error',
 '        item = next(x for x in ret if x["RequestID"] == rid)\n        assert item["intfStatus"] == 1\n        assert item["resCode"] == "101"\n        log("Subnet 更新 CPE 不存在，resCode 101", "PASS")\n\n    def test_empty_box_list_envelope_error'))
# 5
R.append(('    def test_empty_box_list_envelope_error(self, client):\n        resp = client.add([])',
 '    def test_empty_box_list_envelope_error(self, client):\n        """空 BOXResList：信封 Code 非 0000、ret 为空。"""\n        resp = client.add([])'))
R.append(('        assert err["Code"] != "0000"\n        assert ret == []\n',
 '        assert err["Code"] != "0000"\n        assert ret == []\n        log("空 BOXResList 被信封拦截", "PASS")\n'))
# 6
R.append(('    def test_requestid_too_long(self, client):\n        rid = "1234567890123456"  # 16 字符',
 '    def test_requestid_too_long(self, client):\n        """RequestID 超 15 字符：同步校验 resCode 100。"""\n        rid = "1234567890123456"  # 16 字符'))
R.append(('        assert item["resCode"] == "100"\n        assert "1 to 15" in item["resmsg"]\n',
 '        assert item["resCode"] == "100"\n        assert "1 to 15" in item["resmsg"]\n        log("RequestID 超长返回 resCode 100", "PASS")\n'))
# 7
R.append(('    def test_missing_sxt_tag(self, client):\n        tag = find_sxt_tag(CPEGW_NODE)',
 '    def test_missing_sxt_tag(self, client):\n        """缺 sxt_nni_ip 标签(103)：异步处理失败 processID=3。"""\n        tag = find_sxt_tag(CPEGW_NODE)'))
R.append(('            item = client.wait_terminal(rid, timeout=90)\n            assert item["processID"] == PROCESS_FAILED\n        finally:',
 '            item = client.wait_terminal(rid, timeout=90)\n            assert item["processID"] == PROCESS_FAILED\n            log("缺 sxt_nni_ip 异步失败，processID=3", "PASS")\n        finally:'))
# 8
R.append(('    def test_vxlan_invalid(self, client):\n        rid = unique_rid()\n        client.add([make_box(rid, vxlanSrcIp="1.1.1.1", vxlanDstIp="1.1.1.1")])',
 '    def test_vxlan_invalid(self, client):\n        """vxlan 参数与节点标签不符(114)：异步失败 processID=3。"""\n        rid = unique_rid()\n        client.add([make_box(rid, vxlanSrcIp="1.1.1.1", vxlanDstIp="1.1.1.1")])'))
R.append(('        client.add([make_box(rid, vxlanSrcIp="1.1.1.1", vxlanDstIp="1.1.1.1")])\n        item = client.wait_terminal(rid, timeout=90)\n        assert item["processID"] == PROCESS_FAILED\n',
 '        client.add([make_box(rid, vxlanSrcIp="1.1.1.1", vxlanDstIp="1.1.1.1")])\n        item = client.wait_terminal(rid, timeout=90)\n        assert item["processID"] == PROCESS_FAILED\n        log("vxlan 参数不符异步失败，processID=3", "PASS")\n'))
# 9
R.append(('    def test_application_not_found(self, client):\n        rid = unique_rid()',
 '    def test_application_not_found(self, client):\n        """gwDevID 无对应 application(113)：异步失败 processID=3。"""\n        rid = unique_rid()'))
R.append(('        client.add([make_box(rid, gw=INVALID_GW)])\n        item = client.wait_terminal(rid, timeout=90)\n        assert item["processID"] == PROCESS_FAILED\n',
 '        client.add([make_box(rid, gw=INVALID_GW)])\n        item = client.wait_terminal(rid, timeout=90)\n        assert item["processID"] == PROCESS_FAILED\n        log("application 不存在异步失败，processID=3", "PASS")\n'))
# 10
R.append(('    def test_batch_query(self, client):\n        rid1, rid2 = unique_rid(), unique_rid()',
 '    def test_batch_query(self, client):\n        """批量 resultquery：一次能查到两个 RequestID。"""\n        rid1, rid2 = unique_rid(), unique_rid()'))
R.append(('        ids = {x["RequestID"] for x in ret}\n        assert {rid1, rid2} <= ids\n',
 '        ids = {x["RequestID"] for x in ret}\n        assert {rid1, rid2} <= ids\n        log("批量 resultquery 同时命中两个 RequestID", "PASS")\n'))
# 11
R.append(('    def test_unknown_id(self, client):\n        resp = client.result_query(["NO_SUCH_ID_9999"])',
 '    def test_unknown_id(self, client):\n        """查询未知 ID：processID 为 None、resCode 100。"""\n        resp = client.result_query(["NO_SUCH_ID_9999"])'))
R.append(('        item = ret[0]\n        assert item["processID"] is None\n        assert item["resCode"] == "100"\n',
 '        item = ret[0]\n        assert item["processID"] is None\n        assert item["resCode"] == "100"\n        log("未知 ID 查询返回 resCode 100", "PASS")\n'))
# 12
R.append(('    def test_boxinfo_field_present(self, client):\n        resp = client.result_query(["NO_SUCH_ID_9999"])',
 '    def test_boxinfo_field_present(self, client):\n        """查询响应包含 boxInfo 字段。"""\n        resp = client.result_query(["NO_SUCH_ID_9999"])'))
R.append(('        assert "boxInfo" in ret[0]\n',
 '        assert "boxInfo" in ret[0]\n        log("查询响应含 boxInfo 字段", "PASS")\n'))
# 13
R.append(('    def test_patch_invalid_cpe(self, client):\n        resp = client.syn_service(self._payload("R14"), full=False)',
 '    def test_patch_invalid_cpe(self, client):\n        """synservice PATCH 非法 CPE：code 400、子码 131131。"""\n        resp = client.syn_service(self._payload("R14"), full=False)'))
R.append(('        assert body["data"]["cpeList"][0]["code"] == 131131\n\n    def test_put_invalid_cpe(self, client):\n        resp = client.syn_service(self._payload("R14"), full=True)',
 '        assert body["data"]["cpeList"][0]["code"] == 131131\n        log("synservice PATCH 非法 CPE，子码 131131", "PASS")\n\n    def test_put_invalid_cpe(self, client):\n        """synservice PUT 非法 CPE：code 400、子码 131131。"""\n        resp = client.syn_service(self._payload("R14"), full=True)'))
R.append(('        body = resp.json()\n        assert body["code"] == 400\n        assert body["data"]["cpeList"][0]["code"] == 131131\n\n\n# ============================================================\n# 4.2.3',
 '        body = resp.json()\n        assert body["code"] == 400\n        assert body["data"]["cpeList"][0]["code"] == 131131\n        log("synservice PUT 非法 CPE，子码 131131", "PASS")\n\n\n# ============================================================\n# 4.2.3'))
# 15
R.append(('class TestSynPlan:\n    def test_patch_invalid_cpe(self, client):\n        payload = {"cpeList": [{"cpeSerNum": "R14",',
 'class TestSynPlan:\n    def test_patch_invalid_cpe(self, client):\n        """synPlan PATCH 非法 CPE：子码 131131。"""\n        payload = {"cpeList": [{"cpeSerNum": "R14",'))
R.append(('        body = client.syn_plan(payload, full=False).json()\n        assert body["code"] == 400\n        assert body["data"]["cpeList"][0]["code"] == 131131\n',
 '        body = client.syn_plan(payload, full=False).json()\n        assert body["code"] == 400\n        assert body["data"]["cpeList"][0]["code"] == 131131\n        log("synPlan PATCH 非法 CPE，子码 131131", "PASS")\n'))
# 16
R.append(('    def test_put_invalid_cpe(self, client):\n        payload = {"cpeList": [{"cpeSerNum": "R14", "domainList": [',
 '    def test_put_invalid_cpe(self, client):\n        """synPlan PUT 非法 CPE：子码 131131。"""\n        payload = {"cpeList": [{"cpeSerNum": "R14", "domainList": ['))
R.append(('        body = client.syn_plan(payload, full=True).json()\n        assert body["code"] == 400\n        assert body["data"]["cpeList"][0]["code"] == 131131\n',
 '        body = client.syn_plan(payload, full=True).json()\n        assert body["code"] == 400\n        assert body["data"]["cpeList"][0]["code"] == 131131\n        log("synPlan PUT 非法 CPE，子码 131131", "PASS")\n'))
# 17
R.append(('    def test_bad_domain_format(self, client):\n        payload = {"cpeList": [{"cpeSerNum": "R14"}],',
 '    def test_bad_domain_format(self, client):\n        """域名格式错误：子码 131135。"""\n        payload = {"cpeList": [{"cpeSerNum": "R14"}],'))
R.append(('        assert body["data"]["domainList"][0]["code"] == 131135\n',
 '        assert body["data"]["domainList"][0]["code"] == 131135\n        log("域名格式错误，子码 131135", "PASS")\n'))
# 18
R.append(('    def test_bad_srcip_format(self, client):\n        payload = {"cpeList": [{"cpeSerNum": "R14", "srcIpList": [{"srcIp": "not_an_ip"}]}]}',
 '    def test_bad_srcip_format(self, client):\n        """源地址格式错误：子码 131136。"""\n        payload = {"cpeList": [{"cpeSerNum": "R14", "srcIpList": [{"srcIp": "not_an_ip"}]}]}'))
R.append(('        assert body["cpeList"][0]["srcIpList"][0]["code"] == 131136\n',
 '        assert body["cpeList"][0]["srcIpList"][0]["code"] == 131136\n        log("源地址格式错误，子码 131136", "PASS")\n'))
# 19
R.append(('    def test_lan_route_overlap_rejected(self, client):\n        base = make_box(unique_rid(), sn=CPE01_SN',
 '    def test_lan_route_overlap_rejected(self, client):\n        """同 CPE LAN 路由网段冲突(115)：第二个 add 失败。"""\n        base = make_box(unique_rid(), sn=CPE01_SN'))
# 20
R.append(('    def test_full_lifecycle(self, client):\n        rid_add = unique_rid()',
 '    def test_full_lifecycle(self, client):\n        """端到端全生命周期：开通/重复/带宽/两次 Subnet/IP 冲突/关闭。"""\n        rid_add = unique_rid()'))
for i,(a,b) in enumerate(R):
    if a not in s:
        print('MISSING #%d: %r'%(i,a[:60])); continue
    if s.count(a)>1: print('DUP #%d'%i)
    s=s.replace(a,b,1)
io.open(P,'w',encoding='utf-8').write(s)
print('done replacements',len(R))
