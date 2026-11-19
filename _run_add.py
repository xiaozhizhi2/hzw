import sys, json, time
sys.path.insert(0,r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
cl=SharedBoxClient()
rid='AT'+str(int(time.time()))[-9:]
n=str(int(time.time()))[-3:]
box={"RequestID":rid,"boxSerNum":"0S6M1M1AEXJGA","custVPNID":"9"+n,"gwDevID":"172.17.12.26",
 "portName":"eth0","vlanId":3200,"localIp":"10.220.0.1/30","peerIp":"10.220.0.2/30",
 "vxlanSrcIp":"100.149.10.19","vxlanDstIp":"100.94.10.218",
 "lanRouteList":["25.5.99.0/24"],"vpnBandWidth":100}
r=cl.add([box]); print('add',r.status_code,r.text[:200])
time.sleep(1)
q=cl.wait_terminal(rid,timeout=120)
print('RESULT',json.dumps(q,ensure_ascii=False)[:600])
