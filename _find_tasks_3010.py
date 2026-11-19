# -*- coding: utf-8
import pymysql
ids=('a83d94d7-92b8-4d68-9433-547c251b4315','ebbd98e5-83ca-4171-afa3-ad1a7829e9cf')
# enet_job_info
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_job",charset="utf8mb4")
cur=c.cursor()
for t in ids:
    cur.execute("SELECT id FROM enet_job_info WHERE id=%s",(t,)); print('job_info',t,cur.fetchone() or 'NF')
c.close()
# mgr_sbim_operation pending_task_id
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_mgr",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
for t in ids:
    cur.execute("SELECT id,operate_type,status,service_object,pending_task_id FROM mgr_sbim_operation WHERE pending_task_id=%s",(t,))
    print('sbim',t,cur.fetchall() or 'NF')
c.close()
