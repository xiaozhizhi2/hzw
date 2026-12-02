# -*- coding: utf-8 -*-
import json, requests
BASE = "http://172.16.30.171:9203/enetxus/ecr-lcm/v2"
for t in (1, 2, 3):
    try:
        r = requests.get(BASE + "/cloud/sites/SH406", params={"type": t}, timeout=60)
        body = r.json()
        n = len(body) if isinstance(body, list) else "obj"
        print("type", t, "->", r.status_code, "items:", n)
        if t == 2:
            print(json.dumps(body, ensure_ascii=False)[:1500])
    except Exception as e:
        print("type", t, "-> ERROR:", type(e).__name__, str(e)[:120])
