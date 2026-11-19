import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
for n in ('c895db98-90bd-4610-90ce-16aa558be192','e72a7a24-9a91-426d-a9fa-c31fb332fa6d'):
    cur.execute("SELECT node_id,device_id,is_managed FROM mgr_cm_node_device WHERE node_id=%s",(n,))
    for r in cur.fetchall(): print(r)
c.close()
