# -*- coding: utf-8
import sys, time, pymysql
sys.path.insert(0,'D:/cbc/enet-v2-internal-supporting-tools/automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
cl=SharedBoxClient(timeout=30)
rid='ATsgtrace'
box={"RequestID":rid,"boxSerNum":"0S89BZCJ3BYP0","custVPNID":"9601","gwDevID":"172.17.12.26",
 "portName":"eth0","vlanId":3061,"localIp":"10.250.61.1/30","peerIp":"10.250.61.2/30",
 "vxlanSrcIp":"100.149.10.19","vxlanDstIp":"100.94.10.218","lanRouteList":["10.251.61.0/24"],"vpnBandWidth":100}
cl.add([box])
t0=time.time()
while time.time()-t0 < 200:
    print('t+%5.0fs'% (time.time()-t0), 'db=',cl.db_status(rid))
    if cl.db_status(rid) in (1,3): break
    time.sleep(4)
