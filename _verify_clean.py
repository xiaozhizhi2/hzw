# -*- coding: utf-8
import requests
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
   "OrganizationId":"*"}
nodes={'cpe01':'eccb19cd-9fba-4b2d-a98d-6905ee375a11','cpegw':'394cd95a-3ab3-46be-8e93-dd136915b53a'}
for label,n in nodes.items():
    d=requests.get(f'{MGR}/nodes/{n}',headers=H,timeout=20).json()
    print(label,'sync=',d.get('syncState'))
    for p in ['interfaces/ethernets','enet-smartpaths/paths','enet-smartpaths/policies','qos/shaper-policies','qos/shaper-policies/bindings']:
        rows=requests.get(f'{MGR}/config/nodes/{n}/{p}',headers=H,timeout=20).json()['rows']
        print('  ',p,'->',[r.get('fullName') or r.get('name') for r in rows])
