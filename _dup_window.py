# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",
                  database="enet_cu_sdwan",charset="utf8mb4")
cur=c.cursor()
cur.execute("""SELECT request_id,biz_code,sub_action,object_id,description,status,created_time
 FROM cu_request_log
 WHERE created_time BETWEEN '2026-11-16 08:05:00' AND '2026-11-16 08:15:00'
 ORDER BY id""")
for r in cur.fetchall(): print(r)
c.close()
