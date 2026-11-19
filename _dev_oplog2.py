import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT operation,result,state,failed_count,description,created_time,updated_time FROM mgr_dm_device_operation_log WHERE device_sn='0S6M1M1AEXJGA' ORDER BY created_time DESC LIMIT 12")
for r in cur.fetchall(): print(r)
c.close()
