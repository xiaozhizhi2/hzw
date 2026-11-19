# -*- coding: utf-8
import requests, time
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
   "OrganizationId":"*","Content-Type":"application/json"}
for node in ['eccb19cd-9fba-4b2d-a98d-6905ee375a11','394cd95a-3ab3-46be-8e93-dd136915b53a']:
    requests.post(f'{MGR}/config/nodes/{node}/synchronization',headers=H,json={"additionalInfo":None},timeout=30)
for _ in range(40):
    time.sleep(5)
    states={n:requests.get(f'{MGR}/nodes/{n}',headers=H,timeout=20).json().get('syncState')
            for n in ['eccb19cd-9fba-4b2d-a98d-6905ee375a11','394cd95a-3ab3-46be-8e93-dd136915b53a']}
    print(states)
    if all(v in ('Synchronized','Synchronization Failed') for v in states.values()):
        break
