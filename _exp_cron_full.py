# -*- coding: utf-8
import sys, time, pymysql
sys.path.insert(0,'D:/cbc/enet-v2-internal-supporting-tools/automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
cl=SharedBoxClient(timeout=30)
def dbstat(rid):
    c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
    cur=c.cursor(pymysql.cursors.DictCursor); cur.execute("SELECT status,description FROM cu_request_log WHERE request_id=%s",(rid,))
    r=cur.fetchone(); c.close(); return r
def watch(rid,rounds=18):
    for i in range(rounds):
        time.sleep(5)
        db=dbstat(rid); api=cl.query_one(rid)['processID']
        print('  t+%ds'%(5*(i+1)),'db=',db['status'],'api=',api,'desc=',db['description'])
        if db['status'] in (1,3): return db['status']
    return dbstat(rid)['status']
print('add 9060 result:'); watch('ATexp60add')
# 等节点同步
time.sleep(20)
rid='ATexp60del'
print('delete 9060 resp',cl.delete([{"RequestID":rid,"boxSerNum":"0S89BZCJ3BYP0","custVPNID":"9060"}]).status_code)
print('delete result:'); watch(rid)
