# -*- coding: utf-8
import pymysql, json
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_mgr",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("""SELECT id,is_deleted,created_time,cfg_json FROM mgr_cm_node_biz_object
 WHERE node_id='eccb19cd-9fba-4b2d-a98d-6905ee375a11' AND biz_type='Route' ORDER BY created_time""")
for x in cur.fetchall():
    rt=json.loads(x['cfg_json']).get('routes')
    print(x['created_time'],'del=',x['is_deleted'],x['id'][:8],[r.get('route') for r in rt])
c.close()
