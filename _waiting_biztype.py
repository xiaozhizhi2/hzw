# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT biz_type,biz_code,COUNT(*) n FROM cu_request_log WHERE status=0 GROUP BY biz_type,biz_code ORDER BY biz_type")
for r in cur.fetchall(): print(r)
c.close()
