# -*- coding: utf-8
import sys, time, pymysql, requests
sys.path.insert(0,'D:/cbc/enet-v2-internal-supporting-tools/automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
import config
cl=SharedBoxClient(timeout=30)
def dbstat(rid):
    c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
    cur=c.cursor(); cur.execute("SELECT status,description FROM cu_request_log WHERE request_id=%s",(rid,))
    r=cur.fetchone(); c.close(); return r
rid='ATexp60add'
box={"RequestID":rid,"boxSerNum":"0S89BZCJ3BYP0","custVPNID":"9060","gwDevID":"172.17.12.26",
 "portName":"eth0","vlanId":3060,"localIp":"10.250.60.1/30","peerIp":"10.250.60.2/30",
 "vxlanSrcIp":"100.149.10.19","vxlanDstIp":"100.94.10.218","lanRouteList":["10.251.60.0/24"],"vpnBandWidth":100}
print('add resp',cl.add([box]).status_code)
# 不手动触发 job，只观察后台 cron
for i in range(16):
    time.sleep(5)
    db=dbstat(rid); api=cl.query_one(rid)['processID']
    print('t+%ds'%(5*(i+1)),'db=',db,'api=',api)
    if db and db['status'] in (1,3): break
