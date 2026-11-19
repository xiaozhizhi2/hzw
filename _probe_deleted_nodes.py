import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT id,name,is_deleted,organization_id FROM mgr_cm_node WHERE name LIKE '%sharedcpegw%' OR name LIKE '%sharedcpe02%'")
for r in cur.fetchall(): print(r)
c.close()
