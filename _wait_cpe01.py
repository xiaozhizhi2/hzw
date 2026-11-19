# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, r"D:\cbc\enet-v2-internal-supporting-tools\automate_test")
sys.path.insert(0, r"D:\cbc\enet-v2-internal-supporting-tools\automate_test\tests\api")
import test_sharedbox as t
t.wait_synchronized("eccb19cd-9fba-4b2d-a98d-6905ee375a11", 240)
import requests
d = requests.get(f"{t.MGR_BASE}/nodes/eccb19cd-9fba-4b2d-a98d-6905ee375a11",
                 headers=t.MGR_HEADERS, timeout=20).json()
print("cpe01 now:", d.get("syncState"))
