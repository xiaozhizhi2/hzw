import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SHOW COLUMNS FROM mgr_fabric_pop"); cols=[r[0] for r in cur.fetchall()]
print(cols)
cur.execute("SELECT * FROM mgr_fabric_pop"); rows=cur.fetchall()
print('total',len(rows))
for r in rows:
    print({k:str(v)[:40] for k,v in zip(cols,r)})
c.close()
