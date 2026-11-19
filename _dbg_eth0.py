# -*- coding: utf-8
import requests
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
   "OrganizationId":"*"}
node='eccb19cd-9fba-4b2d-a98d-6905ee375a11'
for e in requests.get(f'{MGR}/config/nodes/{node}/interfaces/ethernets',headers=H,timeout=20).json()['rows']:
    print(e.get('name'), e.get('id'), e.get('ifType'), e.get('vrf'))
