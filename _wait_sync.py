# -*- coding: utf-8
import requests, time
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*"}
ids=['eccb19cd-9fba-4b2d-a98d-6905ee375a11','394cd95a-3ab3-46be-8e93-dd136915b53a']
for _ in range(30):
    st={n:requests.get(f'{MGR}/nodes/{n}',headers=H,timeout=20).json().get('syncState') for n in ids}
    print(st)
    if all(v in ('Synchronized','Synchronization Failed') for v in st.values()): break
    time.sleep(6)
