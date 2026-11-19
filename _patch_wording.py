# -*- coding: utf-8 -*-
import io
P = r"D:\cbc\enet-v2-internal-supporting-tools\automate_test\tests\api\test_sharedbox.py"
with io.open(P, "r", encoding="utf-8") as f:
    src = f.read()
n = src.count("信封")
if n != 5:
    raise SystemExit(f"match={n}, abort")
src = src.replace("信封", "外层响应")
with io.open(P, "w", encoding="utf-8", newline="") as f:
    f.write(src)
print("REPLACED", n)
