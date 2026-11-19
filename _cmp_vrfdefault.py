import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SHOW COLUMNS FROM mgr_cm_node_biz_object"); cols=[r[0] for r in cur.fetchall()]
for nm,node in [('ref','e72a7a24-9a91-426d-a9fa-c31fb332fa6d'),('my','394cd95a-3ab3-46be-8e93-dd136915b53a')]:
    cur.execute("SELECT * FROM mgr_cm_node_biz_object WHERE node_id=%s AND biz_type='VRFDefault' AND is_deleted=0",(node,))
    print('===',nm)
    for r in cur.fetchall():
        for k,v in zip(cols,r): print(' ',k,'=',str(v)[:120])
c.close()
