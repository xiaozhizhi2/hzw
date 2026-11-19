# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_job",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
for t in ('enet_job_lock','enet_job_log'):
    cur.execute(f"SHOW COLUMNS FROM {t}")
    cols=[r['Field'] for r in cur.fetchall()]
    print('==',t,cols)
cur.execute("SELECT * FROM enet_job_lock")
for r in cur.fetchall(): print(r)
c.close()
