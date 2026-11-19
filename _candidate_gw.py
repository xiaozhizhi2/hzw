# -*- coding: utf-8
import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
   "OrganizationId":"*"}
node='394cd95a-3ab3-46be-8e93-dd136915b53a'
r=requests.get(f'{MGR}/config/nodes/{node}/candidate',headers=H,timeout=30)
print(r.status_code)
j=r.json()
txt=json.dumps(j,ensure_ascii=False,indent=1)
import re
for line in txt.splitlines():
    if re.search('qos|3001|egress|shaper|interface',line):
        print(line[:160])
