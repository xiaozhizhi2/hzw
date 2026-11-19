# -*- coding: utf-8
import pymysql
conn=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",
                     database="enet_mgr",charset="utf8mb4")
cur=conn.cursor()
cur.execute("SHOW COLUMNS FROM mgr_operation_log")
print([r[0] for r in cur.fetchall()])
conn.close()
