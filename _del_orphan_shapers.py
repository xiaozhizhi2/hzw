# -*- coding: utf-8
import requests
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
   "OrganizationId":"*","Content-Type":"application/json"}
targets={'eccb19cd-9fba-4b2d-a98d-6905ee375a11':'eth0_3001-Rate-out',
         '394cd95a-3ab3-46be-8e93-dd136915b53a':'eth1_3001-Rate-out'}
for node,shname in targets.items():
    rows=requests.get(f'{MGR}/config/nodes/{node}/qos/shaper-policies',headers=H,timeout=20).json()['rows']
    for s in rows:
        if s['name']==shname:
            print(node,shname,requests.delete(f"{MGR}/config/nodes/{node}/qos/shaper-policies/{s['id']}",headers=H,timeout=60).status_code)
