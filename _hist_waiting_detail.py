# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT id,request_id,biz_type,object_id,task_info,created_time FROM cu_request_log WHERE status=0 AND biz_type=6 ORDER BY created_time LIMIT 5")
for r in cur.fetchall():
    print(r['request_id'],r['biz_type'],'obj=',r['object_id'],'task=',r['task_info'],r['created_time'])
c.close()
