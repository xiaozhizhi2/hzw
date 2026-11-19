# -*- coding: utf-8 -*-
import requests, config
H = {"Permissionarn": '[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
     "OrganizationId": "*"}
for node, name in [("eccb19cd-9fba-4b2d-a98d-6905ee375a11", "cpe01"),
                   ("394cd95a-3ab3-46be-8e93-dd136915b53a", "cpegw")]:
    r = requests.get(f"{config.MGR_BASE_URL}/config/nodes/{node}/qos/shaper-policies",
                     headers=H, timeout=20)
    rows = r.json()["rows"]
    print(name)
    for s in rows:
        print("  ", s.get("name"), "rate=", s.get("rateValue"), s.get("rateUnit"),
              "del=", s.get("isDeleted"))
