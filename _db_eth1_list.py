import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
for nm,node in [('ref','e72a7a24-9a91-426d-a9fa-c31fb332fa6d'),('my','394cd95a-3ab3-46be-8e93-dd136915b53a')]:
    cur.execute("SELECT id,cfg_json FROM mgr_cm_node_biz_object WHERE node_id=%s AND biz_type='InterfaceEthernet' AND is_deleted=0",(node,))
    print('===',nm)
    for r in cur.fetchall():
        d=json.loads(r[1]); print(r[0][:8], d.get('name'), d.get('fullName'))
c.close()
