import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT node_id,device_id,is_managed FROM mgr_cm_node_device WHERE node_id=%s",('394cd95a-3ab3-46be-8e93-dd136915b53a',))
for r in cur.fetchall(): print('cpegw binding:',r)
cur.execute("SELECT node_id,device_id,is_managed FROM mgr_cm_node_device WHERE node_id=%s",('01df4d8e-e4c7-4660-96c8-bd04c07ff963',))
for r in cur.fetchall(): print('cpe01 binding:',r)
c.close()
