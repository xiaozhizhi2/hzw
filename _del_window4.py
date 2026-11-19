# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("""SELECT request_id,biz_code,description,status,created_time FROM cu_request_log
 WHERE created_time BETWEEN '2026-11-17 04:12:00' AND '2026-11-17 04:14:30' ORDER BY id""")
for x in cur.fetchall(): print(x)
c.close()
