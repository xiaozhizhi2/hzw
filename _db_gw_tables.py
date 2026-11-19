import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT DISTINCT serial_num,gw_mgmt_ip,gw_info FROM cu_gateway_vpn WHERE gw_mgmt_ip='172.17.12.15' LIMIT 5")
for r in cur.fetchall():
    print('===',r[0],r[1]); print(r[2])
print('--- distinct gwType/gw_mgmt_ip ---')
cur.execute("SELECT DISTINCT gw_mgmt_ip, JSON_EXTRACT(gw_info,'$.gwType') FROM cu_gateway_vpn")
for r in cur.fetchall(): print(r)
c.close()
