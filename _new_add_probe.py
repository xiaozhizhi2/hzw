# -*- coding: utf-8
import sys, time
sys.path.insert(0,'D:/cbc/enet-v2-internal-supporting-tools/automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
cl=SharedBoxClient(timeout=30)
rid='ATnewprobe'
box={"RequestID":rid,"boxSerNum":"0S89BZCJ3BYP0","custVPNID":"9401","gwDevID":"172.17.12.26",
 "portName":"eth0","vlanId":3040,"localIp":"10.250.40.1/30","peerIp":"10.250.40.2/30",
 "vxlanSrcIp":"100.149.10.19","vxlanDstIp":"100.94.10.218","lanRouteList":["10.251.40.0/24"],"vpnBandWidth":100}
print('add',cl.add([box]).status_code)
item=cl.wait_terminal(rid,timeout=200)
print('terminal ->',item['processID'],item.get('resCode'),item.get('resmsg'))
