# -*- coding: utf-8 -*-
import json, requests
BASE = "http://172.16.30.171:9203/enetxus/ecr-lcm/v2"
r = requests.get(BASE + "/cloud/sites/SH406", params={"type": 3, "clusterName": "SH406-RND"}, timeout=150)
data = r.json()
json.dump(data, open(r"D:\cbc\hzw\_test_vlans.json","w",encoding="utf-8"), ensure_ascii=False, indent=2)
vlans = data.get("netboxVlans", [])
print("total vlans:", len(vlans))
from collections import Counter
print(Counter(v.get("resourcesType") for v in vlans))
print("--- Internet / PDIA ---")
for v in vlans:
    if v.get("resourcesType") in ("Internet", "PDIA-BGP"):
        print(json.dumps(v, ensure_ascii=False))
