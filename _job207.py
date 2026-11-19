# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_job",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT * FROM enet_job_info WHERE id=207")
r=cur.fetchone()
if r:
    for k,v in r.items(): print(k,'=',v)
else:
    print('207 not found; listing ids around 200')
    cur.execute("SELECT id,job_desc,executor_route_str,trigger_status FROM enet_job_info WHERE id BETWEEN 200 AND 215")
    for x in cur.fetchall(): print(x)
c.close()
