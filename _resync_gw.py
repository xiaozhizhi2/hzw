# -*- coding: utf-8
import requests, time
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*","Content-Type":"application/json"}
node='394cd95a-3ab3-46be-8e93-dd136915b53a'
for attempt in range(4):
    requests.post(f'{MGR}/config/nodes/{node}/synchronization',headers=H,json={"additionalInfo":None},timeout=60)
    end=time.time()+90
    while time.time()<end:
        s=requests.get(f'{MGR}/nodes/{node}',headers=H,timeout=20).json().get('syncState')
        if s=='Synchronized':
            print('synced on attempt',attempt); raise SystemExit
        if s=='Synchronization Failed':
            break
        time.sleep(6)
    print('retry',attempt+1)
print('final',requests.get(f'{MGR}/nodes/{node}',headers=H,timeout=20).json().get('syncState'))
