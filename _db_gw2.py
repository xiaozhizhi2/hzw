import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT serial_num,cust_vpn_id,gw_mgmt_ip,gw_info,status FROM cu_gateway_vpn WHERE is_deleted=0 ORDER BY id DESC LIMIT 3")
for r in cur.fetchall():
    print('===',r[0],r[1],r[2],'status',r[4])
    print(r[3][:700])
c.close()
