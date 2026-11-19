# -*- coding: utf-8 -*-
import pymysql, json
c = pymysql.connect(host="172.17.9.193", user="root", password="Oracle@2018",
                    database="enet_cu_sdwan", charset="utf8mb4")
cur = c.cursor(pymysql.cursors.DictCursor)
cur.execute("SHOW COLUMNS FROM cu_cpe_vpn")
print("columns:", [r["Field"] for r in cur.fetchall()])
cur.execute("SELECT * FROM cu_cpe_vpn")
for row in cur.fetchall():
    print("=== row id=", row.get("id"), "serial=", row.get("serial_num"))
    for k, v in row.items():
        if k in ("id", "serial_num"):
            continue
        if isinstance(v, str) and v and v[0] in "{[":
            try:
                d = json.loads(v)
                keys = list(d.keys()) if isinstance(d, dict) else f"list[{len(d)}]"
                print("  ", k, "JSON keys=", keys)
            except Exception:
                print("  ", k, "=", str(v)[:80])
        else:
            print("  ", k, "=", str(v)[:80])
c.close()
