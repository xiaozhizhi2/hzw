import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
data={}
for nm,node in [('ref','e72a7a24-9a91-426d-a9fa-c31fb332fa6d'),('my','394cd95a-3ab3-46be-8e93-dd136915b53a')]:
    cur.execute("SELECT cfg_json FROM mgr_cm_node_biz_object WHERE node_id=%s AND biz_type='VRF' AND is_deleted=0",(node,))
    data[nm]=sorted([json.loads(r[0]) for r in cur.fetchall()],key=lambda x:x.get('name',''))
for nm in ('ref','my'):
    print('===',nm)
    for d in data[nm]: print(json.dumps(d,ensure_ascii=False,sort_keys=True))
c.close()
