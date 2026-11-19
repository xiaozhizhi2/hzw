# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_mgr",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("""SELECT service,service_object,operate_type,status,description,created_time FROM mgr_sbim_operation
 WHERE node_id='eccb19cd-9fba-4b2d-a98d-6905ee375a11' AND created_time BETWEEN '2026-11-17 04:11:00' AND '2026-11-17 04:16:00'
 ORDER BY id""")
for r in cur.fetchall(): print(r)
c.close()
