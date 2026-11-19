# -*- coding: utf-8
import requests, time
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
   "OrganizationId":"*","Content-Type":"application/json"}
NODES=['eccb19cd-9fba-4b2d-a98d-6905ee375a11','394cd95a-3ab3-46be-8e93-dd136915b53a']
for n in NODES:
    print('sync',n,requests.post(f'{MGR}/config/nodes/{n}/synchronization',headers=H,json={"additionalInfo":None},timeout=60).status_code)
deadline=time.time()+240
while time.time()<deadline:
    states=[]
    for n in NODES:
        j=requests.get(f'{MGR}/nodes/{n}',headers=H,timeout=20).json()
        states.append(j.get('syncState'))
    print(states)
    if all(s=='Synchronized' for s in states):
        print('ALL SYNCED'); break
    time.sleep(8)
