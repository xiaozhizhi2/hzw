# -*- coding: utf-8
import pymysql, json
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT status,description,task_info FROM cu_request_log WHERE request_id='ATn_band'")
r=cur.fetchone(); print('status',r['status'],'desc',r['description']); subs=json.loads(r['task_info']) if r['task_info'] else []
c.close()
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_mgr",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
for s in subs:
    cur.execute("SELECT operate_type,status,description FROM mgr_sbim_operation WHERE id=%s",(s,))
    print(s,cur.fetchall())
c.close()
