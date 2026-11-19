import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT id,task_info,description,request_pub_info FROM cu_request_log WHERE request_id IN ('261112000000030','261112000000031')")
for r in cur.fetchall():
    print('id',r[0]); print('task_info',r[1]); print('desc',r[2]); print('pub',r[3]); print('---')
c.close()
