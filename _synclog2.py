import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT node_id,operation_id,description,created_time FROM mgr_cm_cfg_sync_log WHERE node_id='01df4d8e-e4c7-4660-96c8-bd04c07ff963' ORDER BY created_time DESC LIMIT 15")
for r in cur.fetchall(): print(r)
c.close()
