# -*- coding: utf-8 -*-
import json, requests
doc = requests.get("http://172.16.30.171:9203/v3/api-docs", timeout=20).json()
json.dump(doc, open(r"D:\cbc\hzw\_ecr_openapi.json","w",encoding="utf-8"), ensure_ascii=False, indent=2)
print("paths:")
for p, methods in doc["paths"].items():
    for m in methods:
        if m in ("post","get","put","delete"):
            print(m.upper(), p)
