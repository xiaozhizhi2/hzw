import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor()
cur.execute("SHOW TABLES")
for r in cur.fetchall():
    if any(k in r[0].lower() for k in ('log','request','audit','history','job','task')):
        print(r[0])
c.close()
