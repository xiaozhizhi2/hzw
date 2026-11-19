# -*- coding: utf-8
import sys, time, pymysql
sys.path.insert(0,'D:/cbc/enet-v2-internal-supporting-tools/automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
cl=SharedBoxClient(timeout=30)
ids=('ATe94e6ff69','ATcfc13bf2b')
def st():
    c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
    cur=c.cursor(pymysql.cursors.DictCursor); cur.execute("SELECT request_id,status FROM cu_request_log WHERE request_id IN %s",(ids,))
    r={x['request_id']:x['status'] for x in cur.fetchall()}; c.close(); return r
print('job',cl.run_job(timeout=60).status_code)
for i in range(14):
    time.sleep(5); print('t+%ds'%((i+1)*5),st())
