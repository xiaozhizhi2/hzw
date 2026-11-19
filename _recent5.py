# -*- coding: utf-8 -*-
import pymysql, datetime
print("now:", datetime.datetime.now())
conn = pymysql.connect(host="172.17.9.193", user="root", password="Oracle@2018",
                       database="enet_cu_sdwan", charset="utf8mb4",
                       cursorclass=pymysql.cursors.DictCursor)
cur = conn.cursor()
cur.execute("SELECT request_id,biz_code,status,created_time,task_info FROM cu_request_log "
            "ORDER BY created_time DESC LIMIT 5")
for r in cur.fetchall():
    print(r["created_time"], r["status"], r["biz_code"], r["request_id"],
          "task_info_len=", len(r["task_info"] or "[]"))
conn.close()
