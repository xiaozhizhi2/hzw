import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT request_id,biz_code,status,description,created_time FROM cu_request_log WHERE created_time>='2026-11-12 08:00' ORDER BY created_time")
for r in cur.fetchall(): print(r)
c.close()
