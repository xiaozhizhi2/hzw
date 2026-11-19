# -*- coding: utf-8
import sys
sys.path.insert(0,'D:/cbc/enet-v2-internal-supporting-tools/automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
cl=SharedBoxClient(timeout=30)
for i,vpn in enumerate(('9008','9f18')):
    rid='ATclean'+str(i)
    cl.delete([{"RequestID":rid,"boxSerNum":"0S89BZCJ3BYP0","custVPNID":vpn}])
    print(vpn,cl.wait_terminal(rid,timeout=200)['processID'])
