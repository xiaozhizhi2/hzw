# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, r"D:\cbc\enet-v2-internal-supporting-tools\automate_test")
sys.path.insert(0, r"D:\cbc\enet-v2-internal-supporting-tools\automate_test\tests\api")
import test_sharedbox as t

print("nodes:", [(x["node"], x["sn"], x["base"]) for x in t._CLEAN_NODES])
t._safe(t._clean_mgr)
print("mgr clean OK")
t._safe(t._clean_cpe_vpn)
print("cpe_vpn clean OK")
t._safe(t._trigger_sync)
print("sync trigger OK")
for item in t._CLEAN_NODES:
    t._safe(t.wait_synchronized, item["node"], 60)
print("ALL CLEANUP FUNCTIONS RAN WITHOUT ERROR")
