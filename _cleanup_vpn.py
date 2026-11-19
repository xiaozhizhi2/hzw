# -*- coding: utf-8
import sys, uuid
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
c=SharedBoxClient()
SN='0S89BZCJ3BYP0'
for vpn in ['911b','96fe']:
    r='AT'+uuid.uuid4().hex[:9]
    c.delete([{"RequestID":r,"boxSerNum":SN,"custVPNID":vpn}])
    item=c.wait_terminal(r,timeout=180)
    print('delete',vpn,'->',item['processID'])
