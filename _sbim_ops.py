import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT id,operate_type,service,status,retry_quantity,description,created_time FROM mgr_sbim_operation WHERE device_id='90746bde-f9ad-43b7-9b17-a1880beee3cc' AND is_deleted=0 ORDER BY created_time DESC LIMIT 15")
for r in cur.fetchall(): print(r)
print('--- recent task logs ---')
cur.execute("SELECT result,message,description,created_time FROM mgr_sbim_operation_task_log ORDER BY created_time DESC LIMIT 20")
for r in cur.fetchall(): print(r)
c.close()
