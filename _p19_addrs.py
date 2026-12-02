# -*- coding: utf-8 -*-
import json, requests
BASE = "http://172.16.30.171:9203/enetxus/ecr-lcm/v2"
r = requests.get(BASE + "/cloud/sites/SH406", params={"type": 1, "prefixId": 19}, timeout=120)
data = r.json()
addrs = data.get("addresses", [])
print("address count:", len(addrs))
for a in addrs:
    print(json.dumps(a, ensure_ascii=False))
