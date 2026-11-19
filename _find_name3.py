# -*- coding: utf-8
import pymysql
conn=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",
                     database="enet_auth",charset="utf8mb4")
cur=conn.cursor()
cur.execute("SELECT id,name,nickname FROM auth_sso_user WHERE name LIKE %s OR nickname LIKE %s",
            ("%CBC Connect Core%","%CBC Connect Core%"))
print('CBC Connect Core:',cur.fetchall())
cur.execute("SELECT id,name,nickname FROM auth_sso_user WHERE id=%s",
            ("2e546c6f-e94c-469b-84f3-ff5cc740a759",))
print('UUID 2e546c6f:',cur.fetchall())
conn.close()
