# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SHOW COLUMNS FROM cu_cpe_vpn")
print([r['Field'] for r in cur.fetchall()])
cur.execute("SELECT id,serial_num,cust_vpn_id,status,is_deleted,created_time FROM cu_cpe_vpn WHERE serial_num='0S89BZCJ3BYP0' ORDER BY created_time DESC LIMIT 10")
for r in cur.fetchall(): print(r)
c.close()
