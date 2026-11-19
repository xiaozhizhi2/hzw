# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_job",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT id,job_id,executor_handler,trigger_time,trigger_code,trigger_msg,handle_time,handle_code,handle_msg FROM enet_job_log ORDER BY id DESC LIMIT 15")
for r in cur.fetchall():
    print({k:(str(v)[:120] if v is not None else None) for k,v in r.items()})
c.close()
