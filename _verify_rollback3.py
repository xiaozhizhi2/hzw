# -*- coding: utf-8
import pymysql
conn=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",
                     database="enet_mgr",charset="utf8mb4")
cur=conn.cursor()
cur.execute("""SELECT http_method,http_url,object_name,result,created_time FROM mgr_operation_log
 WHERE http_url LIKE '%%eccb19cd-9fba-4b2d-a98d-6905ee375a11%%'
 ORDER BY id DESC LIMIT 30""")
for r in cur.fetchall(): print(r)
conn.close()
