# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_mgr",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
for oid in ('acd8baac-b9e7-48d-b066-2ec1d6ccf1bd','caccc82e-abcd-4f3c-a7e0-d1c43f8581f0'):
    cur.execute("SELECT id,biz_type,name,is_deleted,node_id FROM mgr_cm_node_biz_object WHERE id=%s",(oid,))
    print(cur.fetchone())
c.close()
