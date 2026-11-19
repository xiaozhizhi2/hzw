# -*- coding: utf-8
import pymysql, json
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT description,status,created_time,request_param FROM cu_request_log WHERE request_id=%s",('ATbad22f4cb',))
r=cur.fetchone()
j=json.loads(r['request_param'])
print('desc=',r['description'],'time=',r['created_time'])
print('vlan=',j['vlanId'],'vpn=',j['custVPNID'],'lan=',j['lanRouteList'],'localIp=',j['localIp'])
# 该时间窗所有 add
cur.execute("""SELECT request_id,status,description,created_time,request_param FROM cu_request_log
 WHERE biz_code='IO_AddShareBOXRes' AND created_time BETWEEN '2026-11-17 04:05:00' AND '2026-11-17 04:15:00' ORDER BY id""")
for x in cur.fetchall():
    p=json.loads(x['request_param'])
    print(x['created_time'],'st=',x['status'],'vlan=',p['vlanId'],'vpn=',p['custVPNID'],'lan=',p['lanRouteList'],'desc=',x['description'])
c.close()
