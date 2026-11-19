# -*- coding: utf-8
import sys, uuid
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
c=SharedBoxClient(timeout=30)
rid="AT"+uuid.uuid4().hex[:9]
c.update_subnet([{"RequestID":rid,"boxSerNum":"0S89BZCJ3BYP0","custVPNID":"9b22",
                  "updateType":2,"subnetList":["10.202.1.0/24","10.202.2.0/24"]}])
print(c.wait_terminal(rid, timeout=120))
