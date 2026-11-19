import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=c.cursor()
# biz_type enum meaning - look at distinct biz_type for the gateway and their counts
cur.execute("SELECT biz_type,COUNT(*) FROM cu_id_correlation WHERE serial_num='0NW5QZWQK61BY' GROUP BY biz_type ORDER BY biz_type")
print('gateway biz_types:',cur.fetchall())
cur.execute("SELECT biz_type,COUNT(*) FROM cu_id_correlation WHERE serial_num='0S5ZXRBMKTXJK' GROUP BY biz_type ORDER BY biz_type")
print('box biz_types:',cur.fetchall())
c.close()
