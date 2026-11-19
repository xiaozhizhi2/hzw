# -*- coding: utf-8
import sys, time
sys.path.insert(0,'D:/cbc/enet-v2-internal-supporting-tools/automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
cl=SharedBoxClient(timeout=30)
rids=[]
for j in range(3):
    rid='AT3add%d'%j; rids.append(rid); n=50+j
    box={"RequestID":rid,"boxSerNum":"0S89BZCJ3BYP0","custVPNID":str(9500+j),"gwDevID":"172.17.12.26",
     "portName":"eth0","vlanId":3000+n,"localIp":f"10.250.{n}.1/30","peerIp":f"10.250.{n}.2/30",
     "vxlanSrcIp":"100.149.10.19","vxlanDstIp":"100.94.10.218","lanRouteList":[f"10.251.{n}.0/24"],"vpnBandWidth":100}
    cl.add([box])
print('all 3 submitted at once; now waiting sequentially')
for rid in rids:
    t0=time.time(); item=cl.wait_terminal(rid,timeout=240)
    print(rid,'->',item['processID'],'in %.0fs'%(time.time()-t0))
