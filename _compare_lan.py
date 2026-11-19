# -*- coding: utf-8
import pymysql, json, requests
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",
                  database="enet_cu_sdwan",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
for rid in ("ATdfe7f7898","AT3a12f7f73","AT1e4412524"):
    cur.execute("SELECT request_param FROM cu_request_log WHERE request_id=%s",(rid,))
    p=cur.fetchone()["request_param"]
    j=json.loads(p)
    print(rid,"vlan=",j["vlanId"],"lanRoute=",j["lanRouteList"],"custVPN=",j["custVPNID"])
c.close()
# 当前 mgr cpe01 路由
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*"}
for r in requests.get("http://172.17.9.192:9205/enetxus/mgr/v2/config/nodes/eccb19cd-9fba-4b2d-a98d-6905ee375a11/routes",headers=H,timeout=20).json()["rows"]:
    print("current route obj",r["id"],[rt["route"] for rt in r["routes"]])
