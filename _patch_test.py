# -*- coding: utf-8
import io
p=r'D:\cbc\enet-v2-internal-supporting-tools\automate_test\tests\api\test_sharedbox.py'
src=io.open(p,encoding='utf-8').read()

helper='''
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
                if e["name"] == "eth0")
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

'''

anchor='''@pytest.fixture
def client():
    return SharedBoxClient(timeout=30)'''
assert src.count(anchor)==1, src.count(anchor)
assert 'def ensure_nac_policy' not in src
src=src.replace(anchor, helper+anchor, 1)
io.open(p,'w',encoding='utf-8',newline='').write(src)
print('helper inserted, new length', len(src))
