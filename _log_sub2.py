# -*- coding: utf-8
import pymysql
conn=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",
                     database="enet_cu_sdwan",charset="utf8mb4")
cur=conn.cursor()
cur.execute("""SELECT request_id,sub_action,description,status,created_time FROM cu_request_log
 WHERE request_id=%s ORDER BY id""",("AT2cc680604",))
for r in cur.fetchall(): print(r)
print('--- also recent whitelist logs ---')
cur.execute("""SELECT request_id,sub_action,description,created_time FROM cu_request_log
 ORDER BY id DESC LIMIT 8""")
for r in cur.fetchall(): print(r)
conn.close()
