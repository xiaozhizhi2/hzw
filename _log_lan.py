# -*- coding: utf-8
import pymysql
conn=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",
                     database="enet_cu_sdwan",charset="utf8mb4")
cur=conn.cursor()
for rid in ("AT00eaf7720","AT955201c34"):
    cur.execute("SELECT request_id,sub_action,description,status FROM cu_request_log WHERE request_id=%s",(rid,))
    for r in cur.fetchall(): print(r)
conn.close()
