import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=c.cursor()
for rid in ('ATe3c9941a5','ATc6b6f7469'):
    cur.execute("SELECT request_id,status,request_param,created_time,updated_time FROM cu_request_log WHERE request_id=%s",(rid,))
    r=cur.fetchone()
    print('====',r[0],'status=',r[1],'created=',r[3],'updated=',r[4])
    print('  param=',(r[2] or '')[:200])
c.close()
