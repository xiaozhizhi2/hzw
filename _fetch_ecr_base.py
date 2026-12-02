# -*- coding: utf-8 -*-
import json, requests

BASE = "http://172.16.30.171:9203/enetxus/ecr-lcm/v2"
out = {}

def get(path):
    r = requests.get(BASE + path, timeout=25)
    r.raise_for_status()
    return r.json()

out["site_type1"] = get("/cloud/sites/SH406?type=1")
out["site_type2"] = get("/cloud/sites/SH406?type=2")
out["image_versions"] = get("/cloud/clusters/image-versions")
out["sites"] = get("/cloud/sites?platformName=CBC")
out["platforms"] = get("/vms/platforms")
out["config_templates"] = get("/vms/config-templates?platformName=CBC&siteName=SH406")

with open(r"D:\cbc\hzw\_test_ecr_base.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)

# 摘要
t1 = out["site_type1"]
print("=== type1 keys:", list(t1.keys()))
print("netboxClusters:", t1.get("netboxClusters"))
print("addresses:", t1.get("addresses"))
print("\n=== netboxPrefixes ===")
for p in t1.get("netboxPrefixes", []):
    print(json.dumps(p, ensure_ascii=False))
print("\n=== image version groups ===")
for group in out["image_versions"]:
    for k, v in group.items():
        print("IMG", k, "os=", v.get("os"), "type=", v.get("type"), "nameTemp=", v.get("nameTemp"))
print("\n=== config templates ===")
for t in out["config_templates"]:
    print(json.dumps(t, ensure_ascii=False)[:200])
