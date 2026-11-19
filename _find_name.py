# -*- coding: utf-8
import pymysql
conn=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",charset="utf8mb4")
cur=conn.cursor()
cur.execute("SHOW DATABASES")
dbs=[r[0] for r in cur.fetchall()]
print('databases:',dbs)
# 找 user 相关表
for db in dbs:
    if db in ('information_schema','performance_schema','mysql','sys'): continue
    cur.execute(f"SHOW TABLES FROM `{db}`")
    for (t,) in cur.fetchall():
        if 'user' in t.lower():
            print(db,'.',t)
conn.close()
