# -*- coding: utf-8 -*-
import sys, json, requests, time
sys.path.insert(0, r"D:\cbc\enet-v2-internal-supporting-tools\automate_test")
sys.path.insert(0, r"D:\cbc\enet-v2-internal-supporting-tools\automate_test\tests\api")
import test_sharedbox as t

node = "eccb19cd-9fba-4b2d-a98d-6905ee375a11"
d = requests.get(f"{t.MGR_BASE}/nodes/{node}", headers=t.MGR_HEADERS, timeout=20).json()
for k in ("name", "syncState", "bindingState", "serviceState"):
    print(k, "=", d.get(k))

# 主动触发同步
r = requests.post(f"{t.MGR_BASE}/config/nodes/{node}/synchronization",
                  headers=t.MGR_HEADERS, json={"additionalInfo": None}, timeout=30)
print("sync POST:", r.status_code, r.text[:120])

end = time.time() + 200
while time.time() < end:
    d = requests.get(f"{t.MGR_BASE}/nodes/{node}", headers=t.MGR_HEADERS, timeout=20).json()
    if d.get("syncState") == "Synchronized":
        break
    time.sleep(8)
print("final syncState:", d.get("syncState"))
