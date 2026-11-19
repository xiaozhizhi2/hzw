# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",
                  database="enet_cu_sdwan",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT request_id,description,status,created_time FROM cu_request_log WHERE request_id=%s",
            ("AT1e4412524",))
r=cur.fetchone()
print(r)
# 最近 11:20-11:26 的所有记录，看抖动期失败模式
cur.execute("""SELECT request_id,biz_code,description,status,created_time FROM cu_request_log
 WHERE created_time BETWEEN '2026-11-17 03:18:00' AND '2026-11-17 03:27:00' ORDER BY id""")
for x in cur.fetchall(): print(x)
c.close()
