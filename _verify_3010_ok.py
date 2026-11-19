# -*- coding: utf-8
import sys, time, pymysql
sys.path.insert(0,'D:/cbc/enet-v2-internal-supporting-tools/automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
cl=SharedBoxClient(timeout=30)
def dbstat(rid):
    c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
    cur=c.cursor(pymysql.cursors.DictCursor); cur.execute("SELECT status,description FROM cu_request_log WHERE request_id=%s",(rid,))
    r=cur.fetchone(); c.close(); return r
rid='ATv3010ok'
box={"RequestID":rid,"boxSerNum":"0S89BZCJ3BYP0","custVPNID":"9101","gwDevID":"172.17.12.26",
 "portName":"eth0","vlanId":3010,"localIp":"10.250.10.1/30","peerIp":"10.250.10.2/30",
 "vxlanSrcIp":"100.149.10.19","vxlanDstIp":"100.94.10.218","lanRouteList":["10.251.10.0/24"],"vpnBandWidth":100}
print('add',cl.add([box]).status_code)
res=None
for i in range(20):
    time.sleep(5); db=dbstat(rid)
    print('t+%ds'%(5*(i+1)),'db=',db['status'],'desc=',db['description'])
    if db['status'] in (1,3): res=db['status']; break
# 清理
if res==1:
    time.sleep(15)
    dr='ATdel3010ok'
    cl.delete([{"RequestID":dr,"boxSerNum":"0S89BZCJ3BYP0","custVPNID":"9101"}])
    for i in range(20):
        time.sleep(5); d=dbstat(dr)
        print('del t+%ds'%(5*(i+1)),'db=',d['status'],'desc=',d['description'])
        if d['status'] in (1,3): break
