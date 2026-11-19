# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_mgr",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("""SELECT service,service_object,operate_type,status,description,created_time FROM mgr_sbim_operation
 WHERE device_id='8fa29f13-f885-435b-bdb4-98aaa61a612e' AND created_time BETWEEN '2026-11-17 04:11:00' AND '2026-11-17 04:16:00'
 ORDER BY operation_order,id""")
for r in cur.fetchall(): print(r)
c.close()
