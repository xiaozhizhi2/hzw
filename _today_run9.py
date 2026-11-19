# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT request_id,biz_code,status,created_time FROM cu_request_log WHERE created_time >= '2026-11-17 07:00:00' ORDER BY created_time DESC LIMIT 15")
rows=cur.fetchall()
for r in rows: print(r['request_id'],r['biz_code'],r['status'],r['created_time'])
print('total today-after-7:',len(rows))
c.close()
