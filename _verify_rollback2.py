# -*- coding: utf-8
import pymysql
conn=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",
                     database="enet_mgr",charset="utf8mb4")
cur=conn.cursor()
cur.execute("""SELECT http_method,http_url,object_name,result,created_time FROM mgr_operation_log
 WHERE http_url LIKE '%smartpaths%' AND created_time >= '2026-11-16 00:00:00'
 ORDER BY id DESC LIMIT 25""")
for r in cur.fetchall(): print(r)
conn.close()
