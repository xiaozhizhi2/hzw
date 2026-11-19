import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=c.cursor()
cur.execute("SHOW COLUMNS FROM cu_request_log")
cols=[r[0] for r in cur.fetchall()]
print('cols:',cols)
cur.execute("SELECT * FROM cu_request_log WHERE status=4")
for r in cur.fetchall():
    d=dict(zip(cols,r))
    for k in ('request_id','status','description','request_param'):
        print(k,'=',str(d.get(k))[:300])
    print('---')
c.close()
