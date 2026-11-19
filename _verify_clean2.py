# -*- coding: utf-8
import requests
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
   "OrganizationId":"*"}
M="http://172.17.9.192:9205/enetxus/mgr/v2"
for node,label,keep in [
  ("eccb19cd-9fba-4b2d-a98d-6905ee375a11","cpe01",set()),
  ("394cd95a-3ab3-46be-8e93-dd136915b53a","cpegw",{'eth1_7','eth1_14','eth1_188','eth1_2102'})]:
    d=requests.get(f"{M}/nodes/{node}",headers=H,timeout=20).json()
    print(label,"sync=",d["syncState"])
    for p in ("interfaces/ethernets","routes","enet-smartpaths/paths","enet-smartpaths/policies",
              "qos/shaper-policies","qos/shaper-policies/bindings"):
        rows=requests.get(f"{M}/config/nodes/{node}/{p}",headers=H,timeout=20).json()["rows"]
        nm=[r.get("fullName") or r.get("name") for r in rows]
        if p=="qos/shaper-policies":
            nm=[x for x in nm if not any(x.startswith(k) for k in keep)]
        print("  ",p,"->",nm)
