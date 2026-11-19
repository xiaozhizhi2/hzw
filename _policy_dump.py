# -*- coding: utf-8
import pymysql, json
db=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=db.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT id,name,cfg_json,eav_cfg_json FROM mgr_cm_node_biz_object WHERE node_id=%s AND biz_type='eNetSmartpathPolicy' ORDER BY created_time",('eccb19cd-9fba-4b2d-a98d-6905ee375a11',))
for r in cur.fetchall():
    print('### policy id',r['id'],'name',r['name'])
    print(json.dumps(json.loads(r['cfg_json']),ensure_ascii=False,indent=1)[:4000])
    print()
