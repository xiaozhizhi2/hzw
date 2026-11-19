# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, r"D:\cbc\enet-v2-internal-supporting-tools\automate_test")
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
c = SharedBoxClient()
checks = {
    "AT4e32632f2": True,   # 卡0 下游全Success
    "AT34e43c071": True,   # 卡0 下游全Success
    "ATbd3ba11d4": False,  # 真实失败 task_info空
    "AT8d24a5229": False,  # 真实失败 task_info空
    "NO_SUCH_ID": False,   # 未知
}
ok = True
for rid, expect in checks.items():
    got = c.downstream_success(rid)
    flag = "OK" if got == expect else "WRONG"
    if got != expect:
        ok = False
    print(flag, rid, "got=", got, "expect=", expect)
print("ALL CORRECT" if ok else "HAS MISMATCH")
