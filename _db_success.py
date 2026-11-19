import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT vpn_conf FROM cu_cpe_vpn WHERE serial_num='0S5ZXRBMKTXJK' AND is_deleted=0")
r=cur.fetchone()
d=json.loads(r[0])
for k,v in list(d.items())[:2]:
    print('VPN',k); print(json.dumps(v,indent=1)[:900])
c.close()
