# -*- coding: utf-8
import requests, copy
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
   "OrganizationId":"*","Content-Type":"application/json"}
M="http://172.17.9.192:9205/enetxus/mgr/v2"
gw="394cd95a-3ab3-46be-8e93-dd136915b53a"
obj=requests.get(f"{M}/config/nodes/{gw}/routes",headers=H,timeout=20).json()["rows"][0]
body=copy.deepcopy(obj)
body["routes"]=[rt for rt in body["routes"] if rt["route"]!="10.251.10.0/24"]
body["createdBy"]=""; body["updatedBy"]=""
r=requests.put(f"{M}/config/nodes/{gw}/routes/{obj['id']}",headers=H,json=body,timeout=60)
print("PUT route:",r.status_code,r.text[:200])
# 复核
obj2=requests.get(f"{M}/config/nodes/{gw}/routes",headers=H,timeout=20).json()["rows"][0]
print("remaining routes:",[rt["route"] for rt in obj2["routes"]])
# 删两节点非基线 shaper
for node,keep in [("eccb19cd-9fba-4b2d-a98d-6905ee375a11",set()),
                  ("394cd95a-3ab3-46be-8e93-dd136915b53a",{'eth1_7','eth1_14','eth1_188','eth1_2102'})]:
    for s in requests.get(f"{M}/config/nodes/{node}/qos/shaper-policies",headers=H,timeout=20).json()["rows"]:
        if not any(s["name"].startswith(k) for k in keep):
            print(node,s["name"],requests.delete(f"{M}/config/nodes/{node}/qos/shaper-policies/{s['id']}",headers=H,timeout=60).status_code)
