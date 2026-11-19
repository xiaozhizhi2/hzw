# -*- coding: utf-8 -*-
import pymysql
conn = pymysql.connect(host="172.17.9.193", user="root", password="Oracle@2018",
                       database="enet_cu_sdwan", charset="utf8mb4",
                       cursorclass=pymysql.cursors.DictCursor)
cur = conn.cursor()
cur.execute("SELECT request_id,biz_type,status,description,task_info,created_time "
            "FROM cu_request_log WHERE request_id IN %s",
            (("AT4f87a1eec", "AT5c598d9f8", "AT15d8ee73d"),))
for r in cur.fetchall():
    print(r["created_time"], r["request_id"], r["biz_type"], "status=", r["status"])
    print("  desc=", r["description"])
    print("  task_info=", (r["task_info"] or "")[:120])
conn.close()
