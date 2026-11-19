# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, r"D:\cbc\enet-v2-internal-supporting-tools\automate_test")
sys.path.insert(0, r"D:\cbc\enet-v2-internal-supporting-tools\automate_test\tests\api")
import test_sharedbox as t

sn = "0S89BZCJ3BYP0"
out = t._anchor_sh(sn, "grep CLEANUP_DONE /tmp/cg.out 2>/dev/null || echo NONE")
print("type:", type(out))
print("repr:", repr(out))
