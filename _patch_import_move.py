# -*- coding: utf-8 -*-
import io
P = r"D:\cbc\enet-v2-internal-supporting-tools\automate_test\tests\api\test_sharedbox.py"
with io.open(P, "r", encoding="utf-8") as f:
    src = f.read()
old = "from lib.api.cu_sdwan_sharedbox import ("
new = "from cu_sdwan_sharedbox import ("
c = src.count(old)
if c != 1:
    raise SystemExit(f"match={c}, abort")
src = src.replace(old, new)
with io.open(P, "w", encoding="utf-8", newline="") as f:
    f.write(src)
print("IMPORT UPDATED")
