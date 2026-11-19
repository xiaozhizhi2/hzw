# -*- coding: utf-8
import requests
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
for node in ('eccb19cd-9fba-4b2d-a98d-6905ee375a11','394cd95a-3ab3-46be-8e93-dd136915b53a'):
    r=requests.get(f'http://172.17.9.192:9205/enetxus/mgr/v2/config/nodes/{node}/qos/shaper-policies',headers=H,timeout=30)
    for s in r.json()['rows']:
        print(node[-6:],s['name'],'bandwidth=',s.get('bandwidth'),'default=',s.get('default',{}).get('bandwidth'))
