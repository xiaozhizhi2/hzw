import pymysql, json
c=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT * FROM cu_request_log WHERE request_id='AT5aea11442'")
for r in cur.fetchall():
    print({k:r[k] for k in r if r[k] not in (None,'')})
print('=== all request logs today ===')
cur.execute("SELECT request_id,biz_code,status,description,created_time FROM cu_request_log WHERE created_time>='2026-11-16 08:08:00' ORDER BY created_time")
for r in cur.fetchall():
    print(r['created_time'],r['request_id'],r['biz_code'],'status',r['status'],r['description'])
