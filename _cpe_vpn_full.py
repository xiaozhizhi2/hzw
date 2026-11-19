# -*- coding: utf-8
import pymysql, json
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT port_conf,vpn_conf,route_conf FROM cu_cpe_vpn WHERE serial_num='0S89BZCJ3BYP0'")
r=cur.fetchone()
for col in ('port_conf','vpn_conf','route_conf'):
    print('===',col)
    d=json.loads(r[col])
    for k,v in d.items():
        print(' vpn',k,':',json.dumps(v,ensure_ascii=False)[:300])
c.close()
