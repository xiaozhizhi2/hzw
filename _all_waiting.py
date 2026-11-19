# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT request_id,biz_code,status,created_time,description FROM cu_request_log WHERE status=0 ORDER BY id")
rows=cur.fetchall()
print('waiting count',len(rows))
for x in rows: print(x)
c.close()
