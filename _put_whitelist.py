# -*- coding: utf-8
import requests, json, copy
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
   "OrganizationId":"*","Content-Type":"application/json"}
node='eccb19cd-9fba-4b2d-a98d-6905ee375a11'; pid='99fd5477-bd69-4d09-bb06-4062716fbba5'
pol=next(x for x in requests.get(f'{MGR}/config/nodes/{node}/enet-smartpaths/policies',headers=H,timeout=20).json()['rows'] if x['id']==pid)
b=copy.deepcopy(pol)
b['createdBy']=''; b['updatedBy']=''
for r in b['rules']:
    r['sourceSubnets']=['10.202.1.0/24']
for method,url in [('PUT',f'{MGR}/config/nodes/{node}/enet-smartpaths/policies/{pid}'),
                   ('PUT',f'{MGR}/config/nodes/{node}/enet-smartpaths/policies')]:
    r=requests.request(method,url,headers=H,json=b,timeout=30)
    print(method,url.split('/mgr/v2')[1],r.status_code,r.text[:300])
