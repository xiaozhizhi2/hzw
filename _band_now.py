# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT request_id,biz_code,status,description,created_time FROM cu_request_log WHERE request_id IN ('ATbr_add','ATbr_band') ORDER BY created_time")
for r in cur.fetchall(): print(r['request_id'],r['biz_code'],'status=',r['status'],r['description'],r['created_time'])
c.close()
