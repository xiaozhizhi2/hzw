# -*- coding: utf-8
import requests
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*"}
for node in ('eccb19cd-9fba-4b2d-a98d-6905ee375a11','394cd95a-3ab3-46be-8e93-dd136915b53a'):
    j=requests.get(f'{MGR}/nodes/{node}',headers=H,timeout=20).json()
    routes=requests.get(f'{MGR}/config/nodes/{node}/routes',headers=H,timeout=20).json()['rows']
    shapers=[s['name'] for s in requests.get(f'{MGR}/config/nodes/{node}/qos/shaper-policies',headers=H,timeout=20).json()['rows']]
    print(node,'sync=',j.get('syncState'),'routes=',len(routes),'shapers=',shapers)
