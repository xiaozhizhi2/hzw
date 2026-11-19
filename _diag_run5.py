# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
for rid in ('AT370c53ca9','AT3157edf65','AT483e6a08a'):
    cur.execute("SELECT request_id,biz_code,status,description,created_time FROM cu_request_log WHERE request_id=%s",(rid,))
    print(cur.fetchone())
c.close()
