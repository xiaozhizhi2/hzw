# -*- coding: utf-8
import pymysql, json
db=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=db.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT name,biz_type FROM mgr_cm_node_biz_object WHERE node_id='e72a7a24-9a91-426d-a9fa-c31fb332fa6d' AND is_deleted=0 ORDER BY biz_type,name")
rows=cur.fetchall()
print('reference cbgw15 active objects:',len(rows))
for r in rows:
    print(r['biz_type'],'|',r['name'])
