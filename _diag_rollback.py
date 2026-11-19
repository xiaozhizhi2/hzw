# -*- coding: utf-8
import sys, time, pymysql, requests
sys.path.insert(0,'D:/cbc/enet-v2-internal-supporting-tools/automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
cl=SharedBoxClient(timeout=30)
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*"}
def dbq(rid):
    c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
    cur=c.cursor(pymysql.cursors.DictCursor); cur.execute("SELECT status FROM cu_request_log WHERE request_id=%s",(rid,))
    r=cur.fetchone(); c.close(); return r['status']
def sbim():
    c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_mgr",charset="utf8mb4")
    cur=c.cursor(pymysql.cursors.DictCursor); cur.execute("SELECT operate_type,status,service_object,description,created_time FROM mgr_sbim_operation WHERE is_deleted=0 ORDER BY created_time DESC LIMIT 12")
    r=cur.fetchall(); c.close(); return r
rid='ATrb'
box={"RequestID":rid,"boxSerNum":"0S89BZCJ3BYP0","custVPNID":"9301","gwDevID":"172.17.12.26",
 "portName":"eth0","vlanId":3301,"localIp":"10.250.31.1/30","peerIp":"10.250.31.2/30",
 "vxlanSrcIp":"100.149.10.19","vxlanDstIp":"100.94.10.218","lanRouteList":["10.251.31.0/24"],"vpnBandWidth":100}
print('add',cl.add([box]).status_code)
last=None
for i in range(30):
    s=dbq(rid)
    if s!=last:
        print('t+%ds db='%(3*i),s)
        for r in sbim(): print('   ',r['operate_type'],r['status'],r['service_object'],r['description'])
        last=s
    if s in (1,3): break
    time.sleep(3)
