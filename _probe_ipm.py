import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT name,cfg_json FROM mgr_cm_node_biz_object WHERE node_id='e72a7a24-9a91-426d-a9fa-c31fb332fa6d' AND biz_type='IPMNetwork' AND is_deleted=0 LIMIT 3")
for nm,cfg in cur.fetchall(): print(nm,json.dumps(json.loads(cfg),ensure_ascii=False)[:180])
# InterfaceDummy
cur.execute("SELECT name,cfg_json FROM mgr_cm_node_biz_object WHERE node_id='e72a7a24-9a91-426d-a9fa-c31fb332fa6d' AND biz_type='InterfaceDummy' AND is_deleted=0")
for nm,cfg in cur.fetchall(): print('DUMMY',nm,json.dumps(json.loads(cfg),ensure_ascii=False)[:180])
c.close()
