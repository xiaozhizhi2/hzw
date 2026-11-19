import sys, json
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api import mgr
GW='394cd95a-3ab3-46be-8e93-dd136915b53a'
CPE='3aecda28-5610-4aee-83cf-a0c31215e24d'
for tag,nid in [('GW',GW),('CPE',CPE)]:
    print('==',tag)
    for fn in ['listConnection','listConnectionProtocol','listInterfaceEthernet']:
        rows=mgr.__getattribute__(fn)('',nid,[200]).get('rows',[])
        print(' ',fn,len(rows),[x.get('fullName') or x.get('name') for x in rows])
