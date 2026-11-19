# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",
                   database="enet_mgr",charset="utf8mb4")
cur=c.cursor()
cur.execute("""SELECT operate_type,service,service_object,status,created_time
 FROM mgr_sbim_operation
 WHERE created_time >= '2026-11-16 00:00:00' AND service_object LIKE '%Policy%'
 ORDER BY id DESC LIMIT 25""")
for r in cur.fetchall(): print(r)
c.close()
