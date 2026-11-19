# -*- coding: utf-8
import pymysql, json
db=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=db.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT id,description,created_time FROM mgr_cm_cfg_sync_log WHERE node_id='394cd95a-3ab3-46be-8e93-dd136915b53a' ORDER BY created_time DESC LIMIT 3")
for r in cur.fetchall():
    print(r['created_time'],r['id'])
    print('desc:',r['description'])
    print()
