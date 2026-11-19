# -*- coding: utf-8
import sys, pymysql
sys.path.insert(0,'D:/cbc/enet-v2-internal-supporting-tools/automate_test')
from lib.api.cu_sdwan_sharedbox import SharedBoxClient
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
# 取本次 run4 时间窗各 status 的请求
cur.execute("""SELECT DISTINCT request_id,status FROM cu_request_log
 WHERE created_time BETWEEN '2026-11-17 04:05:00' AND '2026-11-17 04:16:00' """)
dbrows={r['request_id']:r['status'] for r in cur.fetchall()}
c.close()
cl=SharedBoxClient(timeout=30)
ids=list(dbrows)
err,ret=cl.parse_envelope(cl.result_query(ids))
for x in ret:
    rid=x['RequestID']
    print('db.status=',dbrows.get(rid),'-> api.processID=',x['processID'],rid)
