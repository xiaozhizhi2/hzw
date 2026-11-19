# -*- coding: utf-8
import pymysql
db=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=db.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT id,name,biz_type,is_deleted,updated_time FROM mgr_cm_node_biz_object WHERE node_id='394cd95a-3ab3-46be-8e93-dd136915b53a' AND name IN ('eth1.3001','eth1') ORDER BY biz_type,created_time")
for r in cur.fetchall():
    print(r)
