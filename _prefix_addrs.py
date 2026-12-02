# -*- coding: utf-8 -*-
import json, requests
BASE = "http://172.16.30.171:9203/enetxus/ecr-lcm/v2"
for pid in (19, 1):
    r = requests.get(BASE + "/cloud/sites/SH406", params={"type": 1, "prefixId": pid}, timeout=60)
    data = r.json()
    addrs = data.get("addresses", [])
    print("==== prefixId", pid, "address count:", len(addrs))
    for a in addrs:
        print(json.dumps(a, ensure_ascii=False))
