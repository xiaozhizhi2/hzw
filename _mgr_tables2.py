import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor(); cur.execute("SHOW TABLES")
for r in cur.fetchall():
    t=r[0]
    if any(k in t for k in ('node','ethernet','port','config')): print(t)
c.close()
