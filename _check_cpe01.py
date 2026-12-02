# -*- coding: utf-8 -*-
import requests
BASE = "http://172.16.30.171:9203/enetxus/ecr-lcm/v2"
r = requests.get(BASE + "/vms", params={"pageNum":1,"pageSize":50}, timeout=25)
data = r.json()
rows = data.get("rows", [])
print("total:", data.get("total"))
for row in rows:
    if "shared" in row.get("name","").lower():
        print("FOUND:", row.get("name"), "| state:", row.get("instanceState"),
              "| id:", row.get("id"), "| vmApiId:", row.get("vmApiId"), "| sn:", row.get("snCode"))
        for e in row.get("ethNumBindIpAddress", []):
            print("   eth", e.get("ethNum"), e.get("ipAddress"), e.get("macAddress"))
