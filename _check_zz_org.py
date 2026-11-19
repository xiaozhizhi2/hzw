import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT DISTINCT organization_id,zz_organization_id FROM mgr_cm_node_biz_object WHERE node_id=%s",('394cd95a-3ab3-46be-8e93-dd136915b53a',))
for r in cur.fetchall(): print(r)
cur.execute("SELECT DISTINCT organization_id,zz_organization_id FROM mgr_cm_node_biz_object WHERE node_id=%s",('e72a7a24-9a91-426d-a9fa-c31fb332fa6d',))
for r in cur.fetchall(): print('ref',r)
c.close()
