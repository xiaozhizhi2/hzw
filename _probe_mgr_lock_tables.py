import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SHOW TABLES")
ts=[r[0] for r in cur.fetchall()]
print([t for t in ts if any(k in t.lower() for k in ('lock','operation','log','task','job'))])
print('--- all tables ---'); print(ts)
c.close()
