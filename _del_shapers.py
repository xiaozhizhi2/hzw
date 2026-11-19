# -*- coding: utf-8
import requests
BASE='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
   "OrganizationId":"*"}
NODE='eccb19cd-9fba-4b2d-a98d-6905ee375a11'
ids=['1100a9dc-c8b2-446b-8e96-315204f2845b',
     '4ac04d9b-5711-4217-9734-7b375d34f6cc',
     'afed020b-245c-424c-82d1-55de13ff234e']
for i in ids:
    r=requests.delete(f'{BASE}/config/nodes/{NODE}/qos/shaper-policies/{i}',headers=H,timeout=60)
    print(r.status_code,i)
