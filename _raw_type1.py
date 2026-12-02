# -*- coding: utf-8 -*-
import json, requests
BASE = "http://172.16.30.171:9203/enetxus/ecr-lcm/v2"
r = requests.get(BASE + "/cloud/sites/SH406", params={"type": 1}, timeout=60)
data = r.json()
print("top keys:", list(data.keys()) if isinstance(data, dict) else type(data))
print(json.dumps(data, ensure_ascii=False)[:2500])
