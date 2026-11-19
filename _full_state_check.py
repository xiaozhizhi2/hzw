# -*- coding: utf-8 -*-
import requests, config
H = {"Permissionarn": '[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
     "OrganizationId": "*", "Content-Type": "application/json"}
for node, name in [("eccb19cd-9fba-4b2d-a98d-6905ee375a11", "cpe01"),
                   ("394cd95a-3ab3-46be-8e93-dd136915b53a", "cpegw")]:
    B = f"{config.MGR_BASE_URL}/config/nodes/{node}"
    eth = requests.get(f"{B}/interfaces/ethernets", headers=H, timeout=20).json()["rows"]
    print(f"== {name} ethernets ==")
    for e in eth:
        if e.get("vlan"):
            print("  vif", e.get("fullName"), e.get("vlan"), e.get("id"))
    rt = requests.get(f"{B}/routes", headers=H, timeout=20).json()["rows"]
    print("  routes:", [(r.get("id"), r.get("dst")) for r in rt])
    sp = requests.get(f"{B}/enet-smartpaths/paths", headers=H, timeout=20).json()["rows"]
    print("  smartpaths:", [p.get("name") for p in sp])
    pol = requests.get(f"{B}/enet-smartpaths/policies", headers=H, timeout=20).json()["rows"]
    print("  policies:", [p.get("name") for p in pol])
