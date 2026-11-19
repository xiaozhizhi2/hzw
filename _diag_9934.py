# -*- coding: utf-8 -*-
import pymysql, json, requests, config
H = {"Permissionarn": '[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
     "OrganizationId": "*"}
conn = pymysql.connect(host="172.17.9.193", user="root", password="Oracle@2018",
                       database="enet_cu_sdwan", charset="utf8mb4",
                       cursorclass=pymysql.cursors.DictCursor)
cur = conn.cursor()
cur.execute("SELECT port_conf,vpn_conf,route_conf,smp_conf FROM cu_cpe_vpn "
            "WHERE serial_num='0S89BZCJ3BYP0' AND cust_vpn_id IS NULL")
r = cur.fetchone()
conn.close()
for col in ("port_conf", "vpn_conf", "route_conf"):
    d = json.loads(r[col] or "{}")
    print(col, "keys=", list(d.keys()))
smp = json.loads(r["smp_conf"] or "{}")
print("smpMap keys=", list(smp.get("smpMap", {}).keys()))

for node, name in [("eccb19cd-9fba-4b2d-a98d-6905ee375a11", "cpe01"),
                   ("394cd95a-3ab3-46be-8e93-dd136915b53a", "cpegw")]:
    B = f"{config.MGR_BASE_URL}/config/nodes/{node}"
    eth = requests.get(f"{B}/interfaces/ethernets", headers=H, timeout=20).json()["rows"]
    sh = requests.get(f"{B}/qos/shaper-policies", headers=H, timeout=20).json()["rows"]
    rt = requests.get(f"{B}/routes", headers=H, timeout=20).json()["rows"]
    print(f"\n{name}: eth={[(e['fullName'],e.get('vlan')) for e in eth]} "
          f"shapers={[s['name'] for s in sh]} routes={len(rt)}")
