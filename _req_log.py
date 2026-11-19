import pymysql
c=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SHOW COLUMNS FROM cu_request_log")
print('cols:',[x['Field'] for x in cur.fetchall()])
cur.execute("SELECT * FROM cu_request_log WHERE request_id IN ('AT7254ee6cf','ATd5ea6911b','AT00d7246e5') ORDER BY id DESC")
for r in cur.fetchall():
    print({k:r[k] for k in r if r[k] not in (None,'')})
    print('---')
