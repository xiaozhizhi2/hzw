import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SHOW COLUMNS FROM mgr_cm_node_device")
print([r[0] for r in cur.fetchall()])
for node in ['394cd95a-3ab3-46be-8e93-dd136915b53a','e72a7a24-9a91-426d-a9fa-c31fb332fa6d']:
    cur.execute("SELECT * FROM mgr_cm_node_device WHERE node_id=%s",(node,))
    cols=[d[0] for d in cur.description]
    print('===',node)
    for r in cur.fetchall(): print(dict(zip(cols,r)))
c.close()
