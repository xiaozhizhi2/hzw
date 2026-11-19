# -*- coding: utf-8
import requests
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*"}
for n in ('eccb19cd-9fba-4b2d-a98d-6905ee375a11','394cd95a-3ab3-46be-8e93-dd136915b53a'):
    print(n, requests.get(f'http://172.17.9.192:9205/enetxus/mgr/v2/nodes/{n}',headers=H,timeout=20).json().get('syncState'))
r=requests.post('http://172.17.9.192:9213/enetxus/cu-sdwan/v2/internal/job/share-box/logs',data='',timeout=12)
print('9213',r.status_code,r.text[:20])
