import pymysql
c=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_cu_sdwan')
cur=c.cursor()
cur.execute("select id,serial_num,is_deleted,status from cu_cpe_vpn where id='8fd42744-74ed-4ed0-a29e-4a85b275c917'")
print('by id:',cur.fetchall())
cur.execute("select count(*) from cu_cpe_vpn where serial_num='0S6M1M1M1AEXJGA'")
print('count for sn:',cur.fetchone())
