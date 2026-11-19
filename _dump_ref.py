import sys, json
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api import mgr

NODE = 'e72a7a24-9a91-426d-a9fa-c31fb332fa6d'
res = {}
res['describeNode'] = mgr.describeNode('', NODE, [200])

calls = [
    ('listSystemBasic', NODE),
    ('listInterfaceEthernet', NODE),
    ('listConnection', NODE),
    ('listConnectionProtocol', NODE),
    ('listNodeRoutes', NODE),
    ('listNodeV6Routes', NODE),
    ('listNat', NODE),
    ('listNodeFirewalls', NODE),
    ('listNodeInterfaceFirewalls', NODE),
    ('listNodeOspf', NODE),
    ('listNodeBgp', NODE),
    ('listNodeTrack', NODE),
    ('listNodeMultiTrack', NODE),
    ('listNodePolicy', NODE),
    ('listNodeDpi', NODE),
    ('listVrf', NODE),
    ('listVPN', NODE),
    ('listIPSecVPN', NODE),
    ('listQosShaperPolicy', NODE),
    ('listNodeTags', NODE),
]
for name, nid in calls:
    fn = getattr(mgr, name, None)
    if fn is None:
        res[name] = '<missing>'
        continue
    try:
        # 大多数 node-scoped list 签名 (user_tag, nodeId, expected_codes)
        if name == 'listNodePolicy':
            r = fn('', nid, 'all', [200])
        else:
            r = fn('', nid, [200])
        res[name] = r
    except Exception as e:
        res[name] = f'<ERR {e}>'

with open(r'D:\cbc\hzw\_ref_cbgw15.json', 'w', encoding='utf-8') as f:
    json.dump(res, f, ensure_ascii=False, indent=1)

# 打印摘要
for k, v in res.items():
    if isinstance(v, dict):
        rows = v.get('rows')
        n = len(rows) if isinstance(rows, list) else ('keys:' + str(len(v)))
        print(k, '=>', n)
    elif isinstance(v, list):
        print(k, '=> list', len(v))
    else:
        print(k, '=>', str(v)[:60])
