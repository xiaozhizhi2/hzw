import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT biz_type,sub_action,status,description,request_id,created_time FROM cu_request_log ORDER BY created_time DESC LIMIT 6")
for r in cur.fetchall(): print(r)
c.close()
