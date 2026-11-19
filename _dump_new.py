import sys, json
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api import mgr

NEW = '3aecda28-5610-4aee-83cf-a0c31215e24d'
calls = ['listSystemBasic','listInterfaceEthernet','listConnection','listConnectionProtocol',
         'listNodeRoutes','listNodeV6Routes','listNat','listNodeFirewalls','listNodeInterfaceFirewalls',
         'listNodeOspf','listNodeBgp','listNodeTrack','listNodeMultiTrack','listNodeDpi','listVrf',
         'listIPSecVPN','listNodeTags']
for name in calls:
    fn = getattr(mgr, name, None)
    try:
        r = fn('', NEW, [200])
        rows = r.get('rows', [])
        print(name, '=>', len(rows), [x.get('name') for x in rows][:8])
    except Exception as e:
        print(name, 'ERR', str(e)[:50])
