# -*- coding: utf-8
import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
   "OrganizationId":"*"}
node='eccb19cd-9fba-4b2d-a98d-6905ee375a11'
for e in requests.get(f'{MGR}/config/nodes/{node}/interfaces/ethernets',headers=H,timeout=20).json()['rows']:
    print(json.dumps({k:e.get(k) for k in ('id','name','address','ip','ipv4','description','isWan','interfaceType','parent')}, ensure_ascii=False))
    print('keys:', sorted(e.keys()))
    print()
