# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
for rid in ('AT33346a2fb','AT4f6fb9e6a'):
    cur.execute("SELECT request_id,status,description,created_time FROM cu_request_log WHERE request_id=%s",(rid,))
    print(cur.fetchone())
# 04:13:00-04:15:00 全部记录
cur.execute("""SELECT request_id,biz_code,status,description,created_time FROM cu_request_log
 WHERE created_time BETWEEN '2026-11-17 04:13:00' AND '2026-11-17 04:16:00' ORDER BY id""")
for x in cur.fetchall(): print(x)
c.close()
