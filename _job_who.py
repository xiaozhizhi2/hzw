# -*- coding: utf-8
import sys, time, pymysql
sys.path.insert(0,'D:/cbc/enet-v2-internal-supporting-tools/automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
cl=SharedBoxClient(timeout=30)
def snap():
    c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
    cur=c.cursor(pymysql.cursors.DictCursor); cur.execute("SELECT request_id,status,created_time FROM cu_request_log WHERE status IN (0,4)")
    r={x['request_id']:x['status'] for x in cur.fetchall()}; c.close(); return r
before=snap()
print('before waiting/transient count',len(before))
print('job',cl.run_job(timeout=60).status_code)
for i in range(12):
    time.sleep(4); now=snap()
    changed=[(k,before.get(k),now[k]) for k in set(before)|set(now) if before.get(k)!=now.get(k)]
    print('t+%ds'%(4*(i+1)),'count=',len(now),'changed=',changed[:8])
