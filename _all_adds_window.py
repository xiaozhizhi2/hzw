# -*- coding: utf-8
import pymysql, json
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("""SELECT request_id,status,request_param,created_time FROM cu_request_log
 WHERE biz_code='IO_AddShareBOXRes' AND created_time BETWEEN '2026-11-17 03:18:00' AND '2026-11-17 03:26:00' ORDER BY id""")
for x in cur.fetchall():
    j=json.loads(x['request_param'])
    print(x['created_time'],'st=',x['status'],'vlan=',j['vlanId'],'vpn=',j['custVPNID'],'lan=',j['lanRouteList'],'gw=',j['gwDevID'])
c.close()
