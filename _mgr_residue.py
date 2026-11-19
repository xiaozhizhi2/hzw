# -*- coding: utf-8 -*-
import requests, config, json
H = {"Permissionarn": '[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
     "OrganizationId": "*", "Content-Type": "application/json"}
node = "eccb19cd-9fba-4b2d-a98d-6905ee375a11"
B = f"{config.MGR_BASE_URL}/config/nodes/{node}"

n = requests.get(f"{config.MGR_BASE_URL}/nodes/{node}", headers=H, timeout=20).json()
print("syncState:", n.get("syncState"))

print("\n== shapers ==")
for s in requests.get(f"{B}/qos/shaper-policies", headers=H, timeout=20).json()["rows"]:
    print(" ", s.get("id"), s.get("name"), "rate=", s.get("rateValue"))

print("\n== bindings ==")
for b in requests.get(f"{B}/qos/shaper-policies/bindings", headers=H, timeout=20).json()["rows"]:
    print(" ", b.get("id"), b.get("name"))

print("\n== routes ==")
for r in requests.get(f"{B}/routes", headers=H, timeout=20).json()["rows"]:
    print(" ", r.get("id"), json.dumps(r, ensure_ascii=False)[:200])

print("\n== ethernets ==")
for e in requests.get(f"{B}/interfaces/ethernets", headers=H, timeout=20).json()["rows"]:
    print(" ", e.get("id"), e.get("fullName"), "vlan=", e.get("vlan"))

print("\n== smartpaths/policies ==")
for p in requests.get(f"{B}/enet-smartpaths/paths", headers=H, timeout=20).json()["rows"]:
    print(" path", p.get("id"), p.get("name"))
for p in requests.get(f"{B}/enet-smartpaths/policies", headers=H, timeout=20).json()["rows"]:
    print(" policy", p.get("id"), p.get("name"))
