# -*- coding: utf-8 -*-
import pymysql, json
c = pymysql.connect(host="172.17.9.193", user="root", password="Oracle@2018",
                    database="enet_cu_sdwan", charset="utf8mb4")
cur = c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT port_conf,vpn_conf,route_conf,smp_conf FROM cu_cpe_vpn WHERE id=%s",
            ("ff2bfa67-8bf7-4f5b-b35d-71e1e095c31a",))
r = cur.fetchone()
for col in ("port_conf", "vpn_conf", "route_conf"):
    d = json.loads(r[col])
    print("====", col, "95a1 ->", json.dumps(d.get("95a1"), ensure_ascii=False)[:400])
smp = json.loads(r["smp_conf"])
print("==== smp_conf full:", json.dumps(smp, ensure_ascii=False)[:600])
c.close()
