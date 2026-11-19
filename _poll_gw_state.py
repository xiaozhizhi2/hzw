# -*- coding: utf-8
import requests, time
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*"}
node='394cd95a-3ab3-46be-8e93-dd136915b53a'
end=time.time()+120
while time.time()<end:
    s=requests.get(f'{MGR}/nodes/{node}',headers=H,timeout=20).json().get('syncState')
    print(s)
    if s in ('Synchronized','Synchronization Failed'): break
    time.sleep(8)
