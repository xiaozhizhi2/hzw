# -*- coding: utf-8 -*-
import requests, config
H = {"Permissionarn": '[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
     "OrganizationId": "*"}
for node, name in [("eccb19cd-9fba-4b2d-a98d-6905ee375a11", "cpe01"),
                   ("394cd95a-3ab3-46be-8e93-dd136915b53a", "cpegw")]:
    rows = requests.get(f"{config.MGR_BASE_URL}/config/nodes/{node}/interfaces/ethernets",
                        headers=H, timeout=20).json()["rows"]
    print(name, [(e.get("fullName"), e.get("vlan")) for e in rows])
