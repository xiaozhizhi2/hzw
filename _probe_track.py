import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
for nm,node in [('ref','e72a7a24-9a91-426d-a9fa-c31fb332fa6d'),('my','394cd95a-3ab3-46be-8e93-dd136915b53a')]:
    cur.execute("SELECT biz_type,name,cfg_json FROM mgr_cm_node_biz_object WHERE node_id=%s AND is_deleted=0 AND biz_type IN ('eNetTrack','TrackOption')",(node,))
    print('===',nm)
    for bt,nm2,cfg in cur.fetchall(): print(bt,nm2,json.dumps(json.loads(cfg),ensure_ascii=False)[:200])
c.close()
