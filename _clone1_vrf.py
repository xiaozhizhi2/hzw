import sys, json
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api import mgr

REF='e72a7a24-9a91-426d-a9fa-c31fb332fa6d'
NEW='394cd95a-3ab3-46be-8e93-dd136915b53a'
ref=json.load(open(r'D:\cbc\hzw\_ref_cbgw15.json',encoding='utf-8'))

# 1) 创建 VRF
bodies=[]
for x in ref['listVrf']['rows']:
    bodies.append({'name':x['name'],'tableId':x['tableId'],'description':x.get('description')})
print('creating VRFs',[b['name'] for b in bodies])
resp=mgr.createVrf('', NEW, [201], request_body=bodies)
print('resp',resp)
# 核对
got=mgr.listVrf('',NEW,[200]).get('rows',[])
for x in got:
    print(' ',x['name'],x['id'],x['tableId'])
