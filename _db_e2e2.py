import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT serial_num,cust_vpn_id,status,is_deleted,port_conf,vpn_conf,route_conf,smp_conf FROM cu_cpe_vpn WHERE serial_num='0S6M1M1AEXJGA'")
cols=[d[0] for d in cur.description]
for r in cur.fetchall():
    d=dict(zip(cols,r))
    for k,v in d.items(): print(k,'=',str(v)[:400])
c.close()
