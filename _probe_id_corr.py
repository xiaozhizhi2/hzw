import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=c.cursor()
cur.execute("SHOW COLUMNS FROM cu_id_correlation"); print([r[0] for r in cur.fetchall()])
cur.execute("SELECT * FROM cu_id_correlation")
for r in cur.fetchall(): print(r)
c.close()
