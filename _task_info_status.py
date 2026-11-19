# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_job",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SHOW COLUMNS FROM enet_job_info")
print([r['Field'] for r in cur.fetchall()])
for tid in ('d5b266ae-6a5c-4926-8b69-d1882066a7e6','8d258342-1ef1-4082-bc2c-524183fb6699'):
    cur.execute("SELECT * FROM enet_job_info WHERE id=%s",(tid,))
    r=cur.fetchone()
    if r: print({k:v for k,v in r.items() if v not in (None,'')})
    else: print(tid,'not found')
c.close()
