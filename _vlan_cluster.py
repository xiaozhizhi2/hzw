# -*- coding: utf-8 -*-
import json, requests
BASE = "http://172.16.30.171:9203/enetxus/ecr-lcm/v2"
for params in [
    {"type": 3, "clusterName": "SH406-RND"},
    {"type": 2, "clusterName": "SH406-RND"},
]:
    r = requests.get(BASE + "/cloud/sites/SH406", params=params, timeout=150)
    print("====", params)
    print(json.dumps(r.json(), ensure_ascii=False, indent=1)[:2000])
