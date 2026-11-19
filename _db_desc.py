import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT request_id,status,description,task_info FROM cu_request_log WHERE request_id='AT794451434'")
r=cur.fetchone()
if r:
    print('status',r[1]); print('desc',r[2]); print('task_info',str(r[3])[:800])
c.close()
