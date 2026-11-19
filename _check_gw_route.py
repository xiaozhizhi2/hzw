# -*- coding: utf-8
import requests, json
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
   "OrganizationId":"*","Content-Type":"application/json"}
M="http://172.17.9.192:9205/enetxus/mgr/v2"
gw="394cd95a-3ab3-46be-8e93-dd136915b53a"
for r in requests.get(f"{M}/config/nodes/{gw}/routes",headers=H,timeout=20).json()["rows"]:
    cfg=r
    print("route obj",r["id"],"type",r.get("type"))
    for rt in r.get("routes",[]):
        print("   ",rt["route"],"via",rt["nextHop"])
