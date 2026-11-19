import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
for t in ('mgr_sbim_operation','mgr_sbim_operation_task','mgr_sbim_operation_task_info','mgr_sbim_operation_task_log'):
    cur.execute("SHOW COLUMNS FROM %s"%t); print(t,[r[0] for r in cur.fetchall()])
c.close()
