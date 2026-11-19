import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT http_method,http_url,result,message,created_time FROM mgr_operation_log ORDER BY created_time DESC LIMIT 25")
for r in cur.fetchall(): print(r)
c.close()
