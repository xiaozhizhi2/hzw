# -*- coding: utf-8
import pymysql, json
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",
                  database="enet_cu_sdwan",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT request_id,biz_code,sub_action,object_id,description,status,task_info,request_param FROM cu_request_log WHERE request_id=%s",
            ("AT5aea11442",))
r=cur.fetchone()
for k in ("request_id","biz_code","sub_action","object_id","description","status"):
    print(k,"=",r[k])
print("--- task_info ---")
print(r["task_info"])
print("--- request_param (head) ---")
print((r["request_param"] or "")[:600])
c.close()
