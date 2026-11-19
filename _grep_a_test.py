# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, r"D:\cbc\enet-v2-internal-supporting-tools\automate_test")
sys.path.insert(0, r"D:\cbc\enet-v2-internal-supporting-tools\automate_test\tests\api")
import test_sharedbox as t
for sn in ("0S89BZCJ3BYP0", "0S6N8W23YXJ5N"):
    out = t._anchor_sh(sn, "grep -a CLEANUP_DONE /tmp/cg.out 2>/dev/null || echo NONE")
    print(sn, "->", repr(out))
