# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT * FROM cu_request_log WHERE request_id=%s",('AT33346a2fb',))
for k,v in cur.fetchone().items():
    print(k,'=',v)
c.close()
