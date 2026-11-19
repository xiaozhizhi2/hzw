# -*- coding: utf-8
import pymysql, json
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT task_info FROM cu_request_log WHERE request_id IN %s",(('ATe94e6ff69','ATcfc13bf2b'),))
subs=[]
for r in cur.fetchall(): subs += json.loads(r['task_info'])
c.close()
print('subs',subs)
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_mgr",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
for s in subs:
    cur.execute("SELECT id,operate_type,service,status,retry_quantity,description FROM mgr_sbim_operation WHERE id=%s OR pending_task_id=%s",(s,s))
    print(s,cur.fetchall())
c.close()
