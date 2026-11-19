# -*- coding: utf-8
import requests, json
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
node='eccb19cd-9fba-4b2d-a98d-6905ee375a11'
r=requests.get(f'http://172.17.9.192:9205/enetxus/mgr/v2/config/nodes/{node}/qos/shaper-policies',headers=H,timeout=30)
s=[x for x in r.json()['rows'] if '3010' in x['name']][0]
print(json.dumps(s,indent=1,ensure_ascii=False)[:900])
