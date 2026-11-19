# -*- coding: utf-8
import requests, copy
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
   "OrganizationId":"*","Content-Type":"application/json"}
node='eccb19cd-9fba-4b2d-a98d-6905ee375a11'; pid='4baa60ea-b893-494c-95ae-45c6adb1fbf4'
pol=next(x for x in requests.get(f'{MGR}/config/nodes/{node}/enet-smartpaths/policies',headers=H,timeout=20).json()['rows'] if x['id']==pid)
b=copy.deepcopy(b if False else pol)
for r in b['rules']:
    r['sourceSubnets']=['10.202.1.0/24']
r=requests.put(f'{MGR}/config/nodes/{node}/enet-smartpaths/policies/{pid}',headers=H,json=b,timeout=30)
print(r.status_code,r.text[:500])
