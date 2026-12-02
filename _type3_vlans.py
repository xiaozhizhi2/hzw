# -*- coding: utf-8 -*-
import json, requests
BASE = "http://172.16.30.171:9203/enetxus/ecr-lcm/v2"
r = requests.get(BASE + "/cloud/sites/SH406", params={"type": 3}, timeout=150)
print(json.dumps(r.json(), ensure_ascii=False, indent=1)[:3000])
