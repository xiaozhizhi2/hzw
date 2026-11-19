# -*- coding: utf-8
import pymysql, json
db=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=db.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT id,name,biz_type,is_deleted,created_time,cfg_json FROM mgr_cm_node_biz_object WHERE node_id='eccb19cd-9fba-4b2d-a98d-6905ee375a11' AND biz_type LIKE '%Smartpath%Policy%' ORDER BY created_time DESC LIMIT 6")
for r in cur.fetchall():
    print(r['created_time'],r['is_deleted'],r['id'],r['name'])
    if r['cfg_json']:
        c=json.loads(r['cfg_json'])
        print('  top keys:', sorted(c.keys()))
        print('  name/type/priority:', c.get('name'),c.get('type'),c.get('priority'))
    print()
