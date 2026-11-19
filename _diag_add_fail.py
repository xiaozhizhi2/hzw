# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",
                  database="enet_cu_sdwan",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT * FROM cu_request_log WHERE request_id=%s",("AT2ed4a5de2",))
r=cur.fetchone()
if r:
    for k in ("request_id","biz_code","sub_action","object_id","description","status","created_time"):
        print(k,"=",r[k])
    print("--- task_info ---"); print(r["task_info"])
    print("--- request_param ---"); print(r["request_param"])
c.close()
