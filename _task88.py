# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_job",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
for tid in ('cb077512-3f51-4f66-860b-6474c13ead09','cf7dd644-38f5-4acb-be8e-e9a0771dc3d4'):
    cur.execute("SELECT id,job_desc,executor_handler,trigger_status FROM enet_job_info WHERE id=%s",(tid,))
    print(cur.fetchone() or (tid,'not found'))
c.close()
