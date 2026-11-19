# -*- coding: utf-8
import requests, json
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
   "OrganizationId":"*"}
M="http://172.17.9.192:9205/enetxus/mgr/v2"
gw="394cd95a-3ab3-46be-8e93-dd136915b53a"
obj=requests.get(f"{M}/config/nodes/{gw}/routes",headers=H,timeout=20).json()["rows"][0]
print("top keys:",list(obj.keys()))
print(json.dumps(obj,ensure_ascii=False,indent=1)[:2500])
