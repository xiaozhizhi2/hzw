# -*- coding: utf-8
import pymysql
db=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=db.cursor(pymysql.cursors.DictCursor)
cur.execute("SHOW TABLES LIKE '%operation%'")
print([r for r in cur.fetchall()])
cur.execute("SELECT * FROM mgr_operation_log ORDER BY created_time DESC LIMIT 5")
for r in cur.fetchall():
    print({k:str(v)[:200] for k,v in r.items()})
    print()
