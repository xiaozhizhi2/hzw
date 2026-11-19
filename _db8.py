import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT status,COUNT(*) FROM cu_request_log GROUP BY status")
print('dist:',cur.fetchall())
cur.execute("SELECT request_id,description,busi_code FROM cu_request_log WHERE status=4 LIMIT 10")
for r in cur.fetchall(): print('s4:',r)
# check columns available
cur.execute("SHOW COLUMNS FROM cu_request_log")
print('cols:',[r[0] for r in cur.fetchall()])
c.close()
