# -*- coding: utf-8
import pymysql, json
db=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=db.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT port_conf,vpn_conf,route_conf,smp_conf FROM cu_cpe_vpn WHERE id='ff2bfa67-8bf7-4f5b-b35d-71e1e095c31a'")
for r in cur.fetchall():
    for k in r:
        print('###',k)
        print(json.dumps(json.loads(r[k]),ensure_ascii=False,indent=1)[:2500]); print()
