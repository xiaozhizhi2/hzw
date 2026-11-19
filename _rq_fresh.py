# -*- coding: utf-8
import sys, time
sys.path.insert(0,'D:/cbc/enet-v2-internal-supporting-tools/automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
cl=SharedBoxClient(timeout=30)
ra='ATn_add'
box={"RequestID":ra,"boxSerNum":"0S89BZCJ3BYP0","custVPNID":"9802","gwDevID":"172.17.12.26",
 "portName":"eth0","vlanId":3082,"localIp":"10.250.82.1/30","peerIp":"10.250.82.2/30",
 "vxlanSrcIp":"100.149.10.19","vxlanDstIp":"100.94.10.218","lanRouteList":["10.251.82.0/24"],"vpnBandWidth":100}
cl.add([box]); cl.wait_terminal(ra,timeout=200); print('add ok')
rb='ATn_band'
cl.update_band([{"RequestID":rb,"boxSerNum":"0S89BZCJ3BYP0","custVPNID":"9802","vpnBandWidth":300}])
for i in range(10):
    item=cl.query_one(rb)
    print('rq#%d api=%s db=%s'%(i+1,item['processID'],cl.db_status(rb)))
    if cl.db_status(rb) in (1,3): break
    time.sleep(4)
