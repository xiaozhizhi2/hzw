import sys, json
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
import config; config.MGR_OUT_BASE_URL=config.MGR_BASE_URL
from lib.api import mgr
GW='394cd95a-3ab3-46be-8e93-dd136915b53a'
r=mgr.listNodeRoutes('',GW,[200])
for c in r.get('rows',[]):
    print('container',c.get('name'),'vrf',(c.get('vrf') or {}).get('name'),'routes=',len(c.get('routes',[])))
