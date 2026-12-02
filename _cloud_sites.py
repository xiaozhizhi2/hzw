# -*- coding: utf-8 -*-
import json, requests
BASE = "http://172.16.30.171:9203/enetxus/ecr-lcm/v2"
for path in ["/cloud/sites", "/cloud/sites/SH406"]:
    r = requests.get(BASE + path, timeout=25)
    print("==== GET", path, "->", r.status_code)
    try:
        print(json.dumps(r.json(), ensure_ascii=False, indent=1)[:3000])
    except Exception:
        print(r.text[:1500])
