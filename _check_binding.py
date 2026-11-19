import pymysql
conn=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_mgr')
cur=conn.cursor()
cur.execute("SELECT node_id, device_id, is_managed FROM mgr_cm_node_device")
for r in cur.fetchall(): print(r)
