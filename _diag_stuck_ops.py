# -*- coding: utf-8 -*-
import pymysql
ids = ("0ea14cac-9659-4cac-9715-f814444ae3b5", "ab93d994-7d30-429d-9a0d-157892594702")
conn = pymysql.connect(host="172.17.9.193", user="root", password="Oracle@2018",
                       database="enet_mgr", charset="utf8mb4",
                       cursorclass=pymysql.cursors.DictCursor)
cur = conn.cursor()
cur.execute("SELECT id,operate_type,sync_tag,service,status,device_id,created_time "
            "FROM mgr_sbim_operation WHERE id IN (%s,%s)", ids)
for r in cur.fetchall():
    print()
    for k, v in r.items():
        print(k, "=", v)
conn.close()
