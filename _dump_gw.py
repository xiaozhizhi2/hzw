import sys, json
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api import mgr
NEW='394cd95a-3ab3-46be-8e93-dd136915b53a'
for name in ['listInterfaceEthernet','listNodeFirewalls','listNodeInterfaceFirewalls','listVrf','listNodeRoutes','listNodeTrack','listIPSecVPN','listConnection','listNodeTags']:
    try:
        r=getattr(mgr,name)('',NEW,[200]).get('rows',[])
        print(name,len(r),[x.get('fullName') or x.get('name') for x in r])
    except Exception as e:
        print(name,'ERR',str(e)[:40])
