# -*- coding: utf-8 -*-
import pymysql
conn = pymysql.connect(host="172.17.9.193", user="root", password="Oracle@2018",
                       database="enet_cu_sdwan", charset="utf8mb4",
                       cursorclass=pymysql.cursors.DictCursor)
cur = conn.cursor()
cur.execute("""SELECT request_id,biz_code,sub_action,status,created_time,description
               FROM cu_request_log ORDER BY created_time DESC LIMIT 10""")
for r in cur.fetchall():
    print(r["created_time"], r["status"], r["biz_code"], r["sub_action"],
          r["request_id"], (r["description"] or "")[:60])
conn.close()
