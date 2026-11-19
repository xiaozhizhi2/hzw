# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT request_id,biz_code,status,task_info,created_time FROM cu_request_log WHERE status IN (0,4) ORDER BY created_time DESC LIMIT 12")
for r in cur.fetchall(): print(r['request_id'],r['biz_code'],r['status'],r['task_info'],r['created_time'])
c.close()
