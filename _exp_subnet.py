# -*- coding: utf-8
import sys, uuid
sys.path.insert(0, r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
c=SharedBoxClient()
vpn='96fe'
r='AT'+uuid.uuid4().hex[:9]
c.update_subnet([{"RequestID":r,"boxSerNum":"0S89BZCJ3BYP0","custVPNID":vpn,
                  "updateType":1,"subnetList":["10.202.1.0/24"]}])
item=c.wait_terminal(r,timeout=120)
print('subnet result:',item['processID'],item.get('resCode'),item.get('resmsg'))
