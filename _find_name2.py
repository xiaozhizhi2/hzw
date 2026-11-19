# -*- coding: utf-8
import pymysql
conn=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",
                     database="enet_auth",charset="utf8mb4")
cur=conn.cursor()
cur.execute("SHOW COLUMNS FROM auth_sso_user")
print([r[0] for r in cur.fetchall()])
conn.close()
