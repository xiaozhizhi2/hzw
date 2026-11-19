# -*- coding: utf-8
import sys, uuid
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
c=SharedBoxClient(timeout=30)
for vpn in ("9111","9003"):
    rid="AT"+uuid.uuid4().hex[:9]
    c.delete([{"RequestID":rid,"boxSerNum":"0S89BZCJ3BYP0","custVPNID":vpn}])
    print(vpn, c.wait_terminal(rid, timeout=180))
