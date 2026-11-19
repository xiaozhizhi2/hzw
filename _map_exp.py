# -*- coding: utf-8
import sys, time, pymysql
sys.path.insert(0,'D:/cbc/enet-v2-internal-supporting-tools/automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
cl=SharedBoxClient(timeout=30)
def dbq(rid):
    c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
    cur=c.cursor(pymysql.cursors.DictCursor); cur.execute("SELECT status,description FROM cu_request_log WHERE request_id=%s",(rid,))
    r=cur.fetchone(); c.close(); return r
rid='ATmap'
box={"RequestID":rid,"boxSerNum":"0S89BZCJ3BYP0","custVPNID":"9202","gwDevID":"172.17.12.26",
 "portName":"eth0","vlanId":3020,"localIp":"10.250.20.1/30","peerIp":"10.250.20.2/30",
 "vxlanSrcIp":"100.149.20.19","vxlanDstIp":"100.94.20.218","lanRouteList":["10.251.20.0/24"],"vpnBandWidth":100}
print('add',cl.add([box]).status_code)
pairs={}
for i in range(30):
    db=dbq(rid); api=cl.query_one(rid)
    key=(db['status'],api['processID'])
    pairs.setdefault(key,0); pairs[key]+=1
    print('t+%ds'%(3*i),'db=',db['status'],'api=',api['processID'],'resCode=',api.get('resCode'),'desc=',db['description'])
    if db['status'] in (1,3): break
    time.sleep(3)
print('MAPPING PAIRS:',list(pairs))
