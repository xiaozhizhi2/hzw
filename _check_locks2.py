# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_job",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
for t in ('enet_job_lock','enet_job_registry'):
    cur.execute(f"SELECT * FROM {t}")
    rows=cur.fetchall(); print('===',t,len(rows))
    for r in rows[:10]: print(r)
c.close()
