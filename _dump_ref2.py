import sys, json
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api import mgr

NODE = 'c895db98-90bd-4610-90ce-16aa558be192'
res = {}
res['describeNode'] = mgr.describeNode('', NODE, [200])
calls = [
    'listSystemBasic', 'listInterfaceEthernet', 'listConnection', 'listConnectionProtocol',
    'listNodeRoutes', 'listNodeV6Routes', 'listNat', 'listNodeFirewalls',
    'listNodeInterfaceFirewalls', 'listNodeOspf', 'listNodeBgp', 'listNodeTrack',
    'listNodeMultiTrack', 'listNodeDpi', 'listVrf', 'listIPSecVPN', 'listNodeTags',
]
for name in calls:
    fn = getattr(mgr, name, None)
    if fn is None:
        res[name] = '<missing>'; continue
    try:
        res[name] = fn('', NODE, [200])
    except Exception as e:
        res[name] = f'<ERR {e}>'

with open(r'D:\cbc\hzw\_ref_sharedCPE.json', 'w', encoding='utf-8') as f:
    json.dump(res, f, ensure_ascii=False, indent=1)
for k, v in res.items():
    if isinstance(v, dict):
        rows = v.get('rows')
        print(k, '=>', len(rows) if isinstance(rows, list) else 'keys:'+str(len(v)))
    elif isinstance(v, list):
        print(k, '=> list', len(v))
    else:
        print(k, '=>', str(v)[:60])
