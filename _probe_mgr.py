# -*- coding: utf-8
import requests, json
BASE='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
   "OrganizationId":"*","Content-Type":"application/json"}
NODE='eccb19cd-9fba-4b2d-a98d-6905ee375a11'
cands=[
 f'/config/nodes/{NODE}/enet-smartpaths/paths',
 f'/config/nodes/{NODE}/enet-smartpaths/policies',
 f'/config/nodes/{NODE}/enet-smartpaths',
 f'/config/nodes/{NODE}/enet-smartpaths/policy',
 f'/config/nodes/{NODE}/enet-smartpaths/path',
]
for p in cands:
    try:
        r=requests.get(BASE+p,headers=H,timeout=20)
        print(r.status_code,p)
        if r.status_code==200:
            print(r.text[:1500])
    except Exception as e:
        print('ERR',p,e)
    print()
