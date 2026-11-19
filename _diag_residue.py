# -*- coding: utf-8
import pymysql, requests
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
   "OrganizationId":"*"}
M="http://172.17.9.192:9205/enetxus/mgr/v2"
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",
                  database="enet_cu_sdwan",charset="utf8mb4")
cur=c.cursor()
cur.execute("SELECT id,serial_num,cust_vpn_id,status,is_deleted,created_time FROM cu_cpe_vpn ORDER BY created_time DESC LIMIT 8")
print("--- recent cu_cpe_vpn ---")
for x in cur.fetchall(): print(x)
c.close()
node="eccb19cd-9fba-4b2d-a98d-6905ee375a11"
for p in ("interfaces/ethernets","enet-smartpaths/paths","enet-smartpaths/policies","qos/shaper-policies","qos/shaper-policies/bindings"):
    d=requests.get(f"{M}/config/nodes/{node}/{p}",headers=H,timeout=20).json()
    rows=d.get("rows",d)
    print(p,"->",[r.get("fullName") or r.get("name") for r in rows])
