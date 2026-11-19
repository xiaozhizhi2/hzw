import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
for t in ['mgr_cm_node_cfg','mgr_cm_device_node_cfg']:
    cur.execute("SHOW COLUMNS FROM "+t); print('===',t,[r[0] for r in cur.fetchall()])
    for nm,node in [('ref','e72a7a24-9a91-426d-a9fa-c31fb332fa6d'),('my','394cd95a-3ab3-46be-8e93-dd136915b53a')]:
        cur.execute(f"SELECT COUNT(*) FROM {t} WHERE node_id=%s",(node,)); print(' ',nm,cur.fetchone()[0])
c.close()
