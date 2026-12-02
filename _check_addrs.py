# -*- coding: utf-8 -*-
import json, requests
BASE = "http://172.16.30.171:9203/enetxus/ecr-lcm/v2"
r = requests.get(BASE + "/cloud/sites/SH406", params={"type": 1}, timeout=60)
data = r.json()
addrs = data.get("addresses", [])
print("address count:", len(addrs))
for a in addrs:
    ip = a.get("address", "")
    if ip.startswith("172.17.13.") or ip.startswith("192.168.109."):
        print(ip, "| used:", a.get("isUsed"), "| id:", a.get("id"), "| desc:", a.get("description"), "| obj:", a.get("assignedObject"))
