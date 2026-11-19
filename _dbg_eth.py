# -*- coding: utf-8
import requests
BASE='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
   "OrganizationId":"*"}
GW='394cd95a-3ab3-46be-8e93-dd136915b53a'
for p in ['interfaces/ethernets','qos/shaper-policies/bindings','qos/shaper-policies']:
    r=requests.get(f'{BASE}/config/nodes/{GW}/{p}',headers=H,timeout=30)
    print('===',p,r.status_code)
    j=r.json()
    for x in j.get('rows',[]):
        print(x.get('name'), x.get('id'))
