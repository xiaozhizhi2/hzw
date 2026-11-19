# -*- coding: utf-8
import sys, time, pymysql, threading
sys.path.insert(0,'D:/cbc/enet-v2-internal-supporting-tools/automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
cl=SharedBoxClient(timeout=30)
def dbstat():
    c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
    cur=c.cursor(); cur.execute("SELECT status FROM cu_request_log WHERE request_id='AT33346a2fb'")
    s=cur.fetchone()[0]; c.close(); return s
print('before',dbstat())
cl.run_job(timeout=60)
for i in range(12):
    time.sleep(2)
    print('t+%ds'%((i+1)*2),'db=',dbstat(),'api=',cl.query_one('AT33346a2fb')['processID'])
