# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT status,COUNT(*) n FROM cu_request_log WHERE status IN (0,4) GROUP BY status")
print(cur.fetchall())
cur.execute("SELECT request_id,biz_code,created_time FROM cu_request_log WHERE status=4")
print('in-flight(4):',cur.fetchall())
c.close()
