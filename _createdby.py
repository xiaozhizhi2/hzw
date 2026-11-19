# -*- coding: utf-8
import pymysql
db=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=db.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT id,name,created_by,updated_by,created_time,is_deleted FROM mgr_cm_node_biz_object WHERE node_id='eccb19cd-9fba-4b2d-a98d-6905ee375a11' AND biz_type LIKE '%Smartpath%Policy%' ORDER BY created_time")
for r in cur.fetchall():
    print(r['created_time'],r['is_deleted'],r['created_by'],'|',r['updated_by'])
