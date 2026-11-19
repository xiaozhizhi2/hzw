# -*- coding: utf-8 -*-
import io
P = r"D:\cbc\enet-v2-internal-supporting-tools\automate_test\tests\api\test_sharedbox.py"
with io.open(P, "r", encoding="utf-8") as f:
    src = f.read()

# 1) 删除 _clean_cpe_vpn 整个函数
a0 = '''def _clean_cpe_vpn():
    """清 cu_cpe_vpn 聚合行里的测试 vpn key（保留聚合行本身）。"""
    import pymysql
    import json
    conn = pymysql.connect(host="172.17.9.193", user="root", password="Oracle@2018",
                           database="enet_cu_sdwan", charset="utf8mb4")
    try:
        cur = conn.cursor(pymysql.cursors.DictCursor)
        cur.execute("SELECT id,port_conf,vpn_conf,route_conf,smp_conf FROM cu_cpe_vpn "
                    "WHERE serial_num=%s AND cust_vpn_id IS NULL", (CPE01_SN,))
        for row in cur.fetchall():
            port = json.loads(row["port_conf"] or "{}")
            vpn = json.loads(row["vpn_conf"] or "{}")
            route = json.loads(row["route_conf"] or "{}")
            smp = json.loads(row["smp_conf"] or "{}")
            port.clear()
            vpn.clear()
            route.clear()
            smp.get("smpMap", {}).clear()
            cur.execute("UPDATE cu_cpe_vpn SET port_conf=%s,vpn_conf=%s,route_conf=%s,"
                        "smp_conf=%s,updated_time=NOW() WHERE id=%s",
                        (json.dumps(port, ensure_ascii=False), json.dumps(vpn, ensure_ascii=False),
                         json.dumps(route, ensure_ascii=False),
                         json.dumps(smp, ensure_ascii=False), row["id"]))
        conn.commit()
    finally:
        conn.close()


def _trigger_sync():'''
n0 = "def _trigger_sync():"

# 2) 删除 _run_cleanup 里的调用行
a1 = '''    _safe(_clean_device)       # 设备侧清理
    _safe(_clean_cpe_vpn)
    _safe(_trigger_sync)       # 让 mgr 对齐设备'''
n1 = '''    _safe(_clean_device)       # 设备侧清理
    _safe(_trigger_sync)       # 让 mgr 对齐设备'''

for name, old, new in [("fn", a0, n0), ("call", a1, n1)]:
    c = src.count(old)
    if c != 1:
        raise SystemExit(f"{name} match={c}, abort")
    src = src.replace(old, new)

with io.open(P, "w", encoding="utf8", newline="") as f:
    f.write(src)
print("CPE VPN DB REMOVED")
