import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan')
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute('SELECT status, COUNT(*) n FROM cu_request_log GROUP BY status')
print('status counts:', json.dumps(cur.fetchall(),ensure_ascii=False))
cur.execute("SELECT request_id,biz_code,status,description FROM cu_request_log ORDER BY created_time DESC LIMIT 12")
for r in cur.fetchall():
    print(r['status'], r['biz_code'], r['request_id'], (r['description'] or '')[:60])
