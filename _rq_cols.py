# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
cur=c.cursor()
cur.execute("SHOW COLUMNS FROM cu_request_log")
for r in cur.fetchall(): print(r['Field'],r['Type'])
c.close()
