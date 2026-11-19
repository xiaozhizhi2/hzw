# -*- coding: utf-8 -*-
import pymysql, json
rid = "AT84e538343"
conn = pymysql.connect(host="172.17.9.193", user="root", password="Oracle@2018",
                       database="enet_cu_sdwan", charset="utf8mb4",
                       cursorclass=pymysql.cursors.DictCursor)
cur = conn.cursor()
cur.execute("SELECT status,task_info,description FROM cu_request_log WHERE request_id=%s", (rid,))
r = cur.fetchone()
print("status=", r["status"], "desc=", r["description"])
ids = json.loads(r["task_info"] or "[]")
conn.close()

conn2 = pymysql.connect(host="172.17.9.193", user="root", password="Oracle@2018",
                        database="enet_mgr", charset="utf8mb4",
                        cursorclass=pymysql.cursors.DictCursor)
cur2 = conn2.cursor()
cur2.execute("SELECT id,operate_type,status FROM mgr_sbim_operation WHERE id IN %s", (ids,))
for x in cur2.fetchall():
    print(x)
conn2.close()
