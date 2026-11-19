import pymysql
c=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_cu_sdwan')
cur=c.cursor()
cur.execute("select id,is_deleted,status from cu_cpe_vpn where serial_num='0S6M1M1M1AEXJGA'")
for r in cur.fetchall(): print(r)
