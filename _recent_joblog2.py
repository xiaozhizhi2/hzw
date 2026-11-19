# -*- coding: utf-8
import pymysql, datetime
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_job",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT * FROM enet_job_log WHERE job_id=207 ORDER BY id DESC LIMIT 6")
for r in cur.fetchall():
    print('---',r['id'],r['handle_time'],r['handle_code'])
    print('  msg:',(r['handle_msg'] or '')[:500])
c.close()
