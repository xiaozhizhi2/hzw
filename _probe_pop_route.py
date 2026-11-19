import sys, json
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
import config; config.MGR_OUT_BASE_URL=config.MGR_BASE_URL
from lib.api import mgr
GW='394cd95a-3ab3-46be-8e93-dd136915b53a'
r=mgr.listNodeRoutes('',GW,[200])
dflt=next(c for c in r['rows'] if (c.get('vrf') or {}).get('name')=='default')
cid=dflt['id']
new_route={'route':'10.220.10.0/24','nextHop':'10.220.0.1','interfaceObject':None,
           'distance':10,'nextVrf':None,'track':None,'multiTrack':None,'description':None,'relationObjId':None}
body={'id':cid,'nodeId':GW,'organizationId':config.ORGANIZATION_ID,'vrf':dflt['vrf'],'type':'static','routes':dflt['routes']+[new_route]}
try:
    mgr.updateNodeRoute('',GW,cid,[200],request_body=body)
    print('POP return route add OK')
except Exception as e:
    print('POP return route FAILED:',e)
# restore
body['routes']=dflt['routes']
mgr.updateNodeRoute('',GW,cid,[200],request_body=body)
print('restored')
