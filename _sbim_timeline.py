# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_mgr",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("""SELECT service,service_object,status,operate_type,retry_quantity,created_time
 FROM mgr_sbim_operation
 WHERE created_time BETWEEN '2026-11-17 03:23:00' AND '2026-11-17 03:27:00' ORDER BY id""")
for x in cur.fetchall(): print(x)
c.close()
