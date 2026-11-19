# -*- coding: utf-8
import requests, time
BASE='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
   "OrganizationId":"*","Content-Type":"application/json"}
GW='394cd95a-3ab3-46be-8e93-dd136915b53a'
r=requests.post(f'{BASE}/config/nodes/{GW}/synchronization',headers=H,json={"additionalInfo":None},timeout=30)
print('trigger',r.status_code,r.text[:150])
for _ in range(40):
    time.sleep(5)
    d=requests.get(f'{BASE}/nodes/{GW}',headers=H,timeout=20).json()
    print(d.get('syncState'))
    if d.get('syncState') in ('Synchronized','Synchronization Failed'):
        break
