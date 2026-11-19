import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT name,task_type,max_retry_quantity,task_mode,description FROM mgr_sbim_operation_task_info WHERE is_deleted=0")
for r in cur.fetchall(): print(r)
print('--- SyncConf task rows ---')
cur.execute("SELECT id,operation_id,task_id,description,created_time,updated_time FROM mgr_sbim_operation_task WHERE is_deleted=0 AND description LIKE '%Sync%' ORDER BY updated_time DESC LIMIT 10")
for r in cur.fetchall(): print(r)
c.close()
