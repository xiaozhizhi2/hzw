# -*- coding: utf-8 -*-
import requests, config, json
H = {"Permissionarn": '[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
     "OrganizationId": "*", "Content-Type": "application/json"}
node = "eccb19cd-9fba-4b2d-a98d-6905ee375a11"
B = f"{config.MGR_BASE_URL}/config/nodes/{node}"

print("== full route ==")
for r in requests.get(f"{B}/routes", headers=H, timeout=20).json()["rows"]:
    print(json.dumps(r, ensure_ascii=False, indent=1))

print("\n== delete shapers ==")
for s in requests.get(f"{B}/qos/shaper-policies", headers=H, timeout=20).json()["rows"]:
    resp = requests.delete(f"{B}/qos/shaper-policies/{s['id']}", headers=H, timeout=60)
    print(" ", s["name"], resp.status_code)

print("== delete routes ==")
for r in requests.get(f"{B}/routes", headers=H, timeout=20).json()["rows"]:
    resp = requests.delete(f"{B}/routes/{r['id']}", headers=H, timeout=60)
    print(" ", r["id"], resp.status_code)

import time
time.sleep(3)
print("\n== after ==")
print("shapers:", [s["name"] for s in requests.get(f"{B}/qos/shaper-policies", headers=H, timeout=20).json()["rows"]])
print("routes:", len(requests.get(f"{B}/routes", headers=H, timeout=20).json()["rows"]))
