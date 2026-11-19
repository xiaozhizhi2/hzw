import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
ids=('01df4d8e-e4c7-4660-96c8-bd04c07ff963','394cd95a-3ab3-46be-8e93-dd136915b53a','c895db98-90bd-4610-90ce-16aa558be192','e72a7a24-9a91-426d-a9fa-c31fb332fa6d')
cur.execute("SELECT id,name,state,service_state,binding_state FROM mgr_cm_node WHERE id IN %s",(ids,))
for r in cur.fetchall(): print(r)
c.close()
