# -*- coding: utf-8
import pymysql
conn=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",
                     database="enet_cu_sdwan",charset="utf8mb4")
cur=conn.cursor()
cur.execute("""SELECT request_id,biz_code,sub_action,description,status,created_time FROM cu_request_log
 WHERE created_time BETWEEN '2026-11-16 10:15:00' AND '2026-11-16 10:25:00' ORDER BY id""")
for r in cur.fetchall(): print(r)
conn.close()
