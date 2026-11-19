# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, r"D:\cbc\enet-v2-internal-supporting-tools\automate_test")
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
c = SharedBoxClient()
print("current db status for AT4e32632f2:", c.db_status("AT4e32632f2"))
