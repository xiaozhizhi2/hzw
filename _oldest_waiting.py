# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT request_id,biz_code,status,created_time FROM cu_request_log WHERE status=0 ORDER BY created_time LIMIT 10")
for r in cur.fetchall(): print(r)
print('--- total status0 =',)
cur.execute("SELECT COUNT(*) FROM cu_request_log WHERE status=0")
print(cur.fetchone())
c.close()
