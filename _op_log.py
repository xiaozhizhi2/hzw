import pymysql, json
c=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SHOW COLUMNS FROM mgr_operation_log")
print('cols:',[x['Field'] for x in cur.fetchall()])
cur.execute("SELECT * FROM mgr_operation_log WHERE created_time>='2026-11-16 08:09:00' AND created_time<='2026-11-16 08:13:00' ORDER BY created_time")
for r in cur.fetchall():
    print({k:r[k] for k in r if r[k] not in (None,'')})
    print('--')
