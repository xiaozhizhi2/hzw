# -*- coding: utf-8
import pymysql, json
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",
                  database="enet_mgr",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT cfg_json,eav_cfg_json FROM mgr_cm_node_biz_object WHERE id='85028492-78d4-451c-a306-0308522d46bd'")
r=cur.fetchone()
cfg=json.loads(r["cfg_json"])
print("routes in object:")
for rt in cfg.get("routes",[]):
    print("  ",rt["route"],"via",rt["nextHop"],"dist",rt["distance"])
# 同节点是否还有其他 Route（含已删）
cur.execute("SELECT id,name,is_deleted FROM mgr_cm_node_biz_object WHERE node_id='eccb19cd-9fba-4b2d-a98d-6905ee375a11' AND biz_type='Route'")
print("all Route rows:",cur.fetchall())
c.close()
