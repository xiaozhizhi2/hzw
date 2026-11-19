# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_mgr",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT description,created_time FROM mgr_cm_cfg_sync_log WHERE node_id=%s ORDER BY id DESC LIMIT 5",
            ('394cd95a-3ab3-46be-8e93-dd136915b53a',))
rows=cur.fetchall()
print('rows',len(rows))
for r in rows: print(r)
c.close()
