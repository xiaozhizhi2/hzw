import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SHOW COLUMNS FROM mgr_operation_log")
print([r[0] for r in cur.fetchall()])
cur.execute("SELECT * FROM mgr_operation_log ORDER BY created_time DESC LIMIT 8")
cols=[d[0] for d in cur.description]
for r in cur.fetchall():
    print('---')
    for k,v in zip(cols,r): print(k,'=',str(v)[:120])
c.close()
