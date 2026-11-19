import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT id,serial_num,vpn_conf FROM cu_cpe_vpn WHERE serial_num='0S5ZXRBMKTXJK'")
rows=cur.fetchall()
print('rows',len(rows))
if rows:
    print(rows[0][2][:1200])
c.close()
