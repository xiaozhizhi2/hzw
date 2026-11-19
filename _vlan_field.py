# -*- coding: utf-8
import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
   "OrganizationId":"*"}
node='eccb19cd-9fba-4b2d-a98d-6905ee375a11'
for e in requests.get(f'{MGR}/config/nodes/{node}/interfaces/ethernets',headers=H,timeout=20).json()['rows']:
    print(e['id'], '| name=',e['name'],'| fullName=',e.get('fullName'),'| vlan=',e.get('vlan'),'| ipAddresses=',e.get('ipAddresses'),'| wlType=',e.get('wlType'))
