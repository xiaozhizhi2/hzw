import sys, json
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api import mgr
import config
config.MGR_OUT_BASE_URL = config.MGR_BASE_URL
from lib.api import mgr_routingnat as mrn
NEW='394cd95a-3ab3-46be-8e93-dd136915b53a'
ref=json.load(open(r'D:\cbc\hzw\_ref_cbgw15.json',encoding='utf-8'))
vrfs=mgr.listVrf('',NEW,[200]).get('rows',[])
vmap={x['name']:x['id'] for x in vrfs}

def map_vrf(v):
    if not v or not v.get('name') or v['name']=='default':
        return {'name':'default','id':None}
    return {'name':v['name'],'id':vmap[v['name']]}

bodies=[]
for c in ref['listNodeRoutes']['rows']:
    routes=[]
    for r in c['routes']:
        routes.append({
          'route':r['route'],'nextHop':r['nextHop'],'distance':r['distance'],
          'description':r.get('description'),'interfaceObject':None,'nextVrf':None,
          'track':None,'multiTrack':None,'relationObjId':None,
        })
    bodies.append({'nodeId':NEW,'organizationId':config.ORGANIZATION_ID,
                  'vrf':map_vrf(c['vrf']),'type':'static','routes':routes})
print('creating route containers',[(b['vrf']['name'],len(b['routes'])) for b in bodies])
resp=mrn.createNodeRoutes('',NEW,[201],request_body=bodies)
print('resp',resp)
for x in mgr.listNodeRoutes('',NEW,[200]).get('rows',[]):
    print(' ',x['vrf']['name'],len(x['routes']))
