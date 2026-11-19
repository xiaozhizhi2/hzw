import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT request_id,biz_code,status,created_time FROM cu_request_log WHERE status IN (0,2,4) ORDER BY created_time")
for r in cur.fetchall(): print(r)
print('--- status distribution ---')
cur.execute("SELECT status,COUNT(*) FROM cu_request_log GROUP BY status")
for r in cur.fetchall(): print(r)
c.close()
