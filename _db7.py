import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=c.cursor()
for rid in ['261111000000020','261111000000021','261111000000022']:
    cur.execute("SELECT status,description FROM cu_request_log WHERE request_id=%s",(rid,))
    print(rid,cur.fetchone())
cur.execute("SELECT DISTINCT status FROM cu_request_log")
print('all status:',[r[0] for r in cur.fetchall()])
c.close()
