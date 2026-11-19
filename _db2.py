import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan')
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT request_id,status,request_param FROM cu_request_log WHERE biz_code='IO_AddShareBOXRes' AND status=1 ORDER BY created_time DESC LIMIT 2")
for r in cur.fetchall():
    print('=== ',r['request_id'], r['status'])
    print(r['request_param'][:900])
