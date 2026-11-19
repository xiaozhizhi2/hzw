# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_job",charset="utf8mb4")
cur=c.cursor()
cur.execute("SHOW TABLES")
print([r[0] for r in cur.fetchall()])
c.close()
