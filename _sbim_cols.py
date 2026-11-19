import pymysql
c=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_mgr')
cur=c.cursor()
cur.execute('describe mgr_sbim_operation')
for r in cur.fetchall(): print(r[0],r[1])
