# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_job",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("""SELECT trigger_time,handle_time,handle_code,handle_msg,executor_param FROM enet_job_log
 WHERE executor_handler='CheckCuSdwanSharedCpeEventHandler' AND trigger_time BETWEEN '2026-11-17 12:30:00' AND '2026-11-17 12:40:00'
 ORDER BY id""")
for r in cur.fetchall():
    print(r['trigger_time'],'code=',r['handle_code'],'msg=',str(r['handle_msg'])[:300])
c.close()
