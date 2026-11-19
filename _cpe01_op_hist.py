# -*- coding: utf-8 -*-
import pymysql
conn = pymysql.connect(host="172.17.9.193", user="root", password="Oracle@2018",
                       database="enet_mgr", charset="utf8mb4",
                       cursorclass=pymysql.cursors.DictCursor)
cur = conn.cursor()
cur.execute("SELECT id,operate_type,sync_tag,service,status,created_time "
            "FROM mgr_sbim_operation WHERE device_id='8fa29f13-f885-435b-bdb4-98aaa61a612e' "
            "ORDER BY created_time DESC LIMIT 14")
for r in cur.fetchall():
    print(r["created_time"], r["status"], r["operate_type"], r["sync_tag"], r["service"], r["id"][:8])
conn.close()
