import sys, json, time
sys.path.insert(0,r'D:\cbc\enet-v2-internal-supporting-tools\automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
cl=SharedBoxClient()
rid='AT'+str(int(time.time()))[-9:]
box={"peerIp":"100.201.254.6/30","vlanId":346,"gwDevID":"172.17.12.26","localIp":"100.201.254.5/30",
 "portName":"eth0","RequestID":rid,"boxSerNum":"0S6M1M1AEXJGA","custVPNID":"222",
 "lanRouteList":["100.201.5.0/24","100.201.6.0/24"],"vpnBandWidth":30}
r=cl.add([box]); print('add',r.status_code,r.text[:200])
time.sleep(1)
q=cl.wait_terminal(rid,timeout=120)
print('RESULT',json.dumps(q,ensure_ascii=False)[:400])
