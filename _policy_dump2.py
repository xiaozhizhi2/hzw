# -*- coding: utf-8
import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*"}
node='eccb19cd-9fba-4b2d-a98d-6905ee375a11'
pol=next(x for x in requests.get(f'{MGR}/config/nodes/{node}/enet-smartpaths/policies',headers=H,timeout=20).json()['rows'] if x['id']=='99fd5477-bd69-4d09-bb06-4062716fbba5')
print(json.dumps(pol,ensure_ascii=False,indent=1))
