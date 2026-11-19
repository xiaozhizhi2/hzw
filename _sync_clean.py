# -*- coding: utf-8
import requests, time
BASE='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
   "OrganizationId":"*","Content-Type":"application/json"}
NODE='eccb19cd-9fba-4b2d-a98d-6905ee375a11'
r=requests.post(f'{BASE}/config/nodes/{NODE}/synchronization',headers=H,json={"additionalInfo":None},timeout=30)
print('sync trigger',r.status_code,r.text[:200])
for _ in range(40):
    time.sleep(5)
    d=requests.get(f'{BASE}/nodes/{NODE}',headers=H,timeout=20).json()
    print(d.get('syncState'))
    if d.get('syncState') in ('Synchronized','Synchronization Failed'):
        break
