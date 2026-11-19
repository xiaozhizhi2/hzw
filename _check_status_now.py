import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT request_id,status,description FROM cu_request_log WHERE request_id IN ('ATe3c9941a5','ATc6b6f7469')")
for r in cur.fetchall(): print(r)
c.close()
