import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=c.cursor()
cur.execute("SHOW COLUMNS FROM cu_request_log"); print('cols:',[r[0] for r in cur.fetchall()])
for rid in ('ATe3c9941a5','ATc6b6f7469'):
    cur.execute("SELECT * FROM cu_request_log WHERE request_id=%s",(rid,))
    cols=[d[0] for d in cur.description]; r=cur.fetchone()
    d=dict(zip(cols,r))
    print('====',d.get('request_id'),'status=',d.get('status'),'created=',d.get('created_time'))
    print('  param=',(d.get('request_param') or '')[:180])
c.close()
