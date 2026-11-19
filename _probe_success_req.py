import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT request_id,request_param FROM cu_request_log WHERE status=1 AND biz_code='IO_AddShareBOXRes' ORDER BY created_time DESC LIMIT 3")
for r in cur.fetchall():
    print('===',r[0]); print(r[1][:500])
c.close()
