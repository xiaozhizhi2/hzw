import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT status,description,request_id FROM cu_request_log WHERE request_id='261111000000010'")
print('LOG:',cur.fetchone())
# any leftover vpn on our box?
cur.execute("SELECT serial_num,cust_vpn_id,is_deleted,status FROM cu_cpe_vpn WHERE serial_num='0S6N8W23YXJ5N'")
for r in cur.fetchall(): print('VPN:',r)
c.close()
