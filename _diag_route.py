# -*- coding: utf-8
import pymysql, json
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",
                  database="enet_mgr",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("""SELECT id,name,biz_type,is_deleted,cfg_json,created_time FROM mgr_cm_node_biz_object
 WHERE node_id='eccb19cd-9fba-4b2d-a98d-6905ee375a11' AND biz_type='Route'
 ORDER BY created_time DESC LIMIT 20""")
for r in cur.fetchall():
    print(r["id"],r["name"],"deleted=",r["is_deleted"],r["created_time"])
    print("   cfg=",r["cfg_json"][:300])
c.close()
