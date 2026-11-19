# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_mgr",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SHOW COLUMNS FROM mgr_cm_cfg_sync_log")
print([r['Field'] for r in cur.fetchall()])
cur.execute("SELECT * FROM mgr_cm_cfg_sync_log ORDER BY id DESC LIMIT 3")
for r in cur.fetchall():
    print({k:v for k,v in r.items() if v not in (None,'')})
c.close()
