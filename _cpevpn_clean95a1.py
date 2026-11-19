# -*- coding: utf-8 -*-
import pymysql, json
ID = "ff2bfa67-8bf7-4f5b-b35d-71e1e095c31a"
c = pymysql.connect(host="172.17.9.193", user="root", password="Oracle@2018",
                    database="enet_cu_sdwan", charset="utf8mb4")
cur = c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT port_conf,vpn_conf,route_conf,smp_conf FROM cu_cpe_vpn WHERE id=%s", (ID,))
r = cur.fetchone()
port = json.loads(r["port_conf"]); port.pop("95a1", None)
vpn = json.loads(r["vpn_conf"]); vpn.pop("95a1", None)
route = json.loads(r["route_conf"]); route.pop("95a1", None)
smp = json.loads(r["smp_conf"]); smp.get("smpMap", {}).pop("95a1", None)
cur.execute("""UPDATE cu_cpe_vpn SET port_conf=%s, vpn_conf=%s, route_conf=%s, smp_conf=%s,
               updated_time=NOW() WHERE id=%s""",
            (json.dumps(port, ensure_ascii=False), json.dumps(vpn, ensure_ascii=False),
             json.dumps(route, ensure_ascii=False), json.dumps(smp, ensure_ascii=False), ID))
c.commit()
print("port keys:", list(port), "| vpn keys:", list(vpn), "| route keys:", list(route),
      "| smpMap keys:", list(smp.get("smpMap", {})))
c.close()
