# -*- coding: utf-8
import sys, time, pymysql
sys.path.insert(0,'D:/cbc/enet-v2-internal-supporting-tools/automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
cl=SharedBoxClient(timeout=30)
def dbstat(rid):
    c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
    cur=c.cursor(pymysql.cursors.DictCursor); cur.execute("SELECT status,description FROM cu_request_log WHERE request_id=%s",(rid,))
    r=cur.fetchone(); c.close(); return r
print('manual job',cl.run_job(timeout=60).status_code)
for i in range(16):
    time.sleep(5); db=dbstat('ATdel88')
    print('t+%ds'%(5*(i+1)),'db=',db['status'],'desc=',db['description'])
    if db['status'] in (1,3): break
