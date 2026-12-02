# -*- coding: utf-8 -*-
import json, requests
BASE = "http://172.16.30.171:9203/enetxus/ecr-lcm/v2"
for t in (2, 3):
    r = requests.get(BASE + "/cloud/sites/SH406", params={"type": t}, timeout=25)
    print("==== type", t, "->", r.status_code)
    print(json.dumps(r.json(), ensure_ascii=False, indent=1)[:3000])
