# -*- coding: utf-8
import pymysql, json
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT id,cust_vpn_id,is_deleted,port_conf,vpn_conf FROM cu_cpe_vpn WHERE serial_num='0S89BZCJ3BYP0'")
for r in cur.fetchall():
    print('id=',r['id'],'cust=',r['cust_vpn_id'],'del=',r['is_deleted'])
    pc=json.loads(r['port_conf']); vc=json.loads(r['vpn_conf'])
    print('  vpn keys port=',list(pc),'vpn=',list(vc))
c.close()
