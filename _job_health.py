# -*- coding: utf-8 -*-
import pymysql
conn = pymysql.connect(host="172.17.9.193", user="root", password="Oracle@2018",
                       database="enet_cu_sdwan", charset="utf8mb4",
                       cursorclass=pymysql.cursors.DictCursor)
cur = conn.cursor()
cur.execute("SELECT status, COUNT(*) c FROM cu_request_log "
            "WHERE created_time >= DATE_SUB(NOW(), INTERVAL 60 MINUTE) GROUP BY status")
print("last 60min status dist:", {r["status"]: r["c"] for r in cur.fetchall()})

cur.execute("SELECT request_id,biz_code,status,created_time FROM cu_request_log "
            "WHERE created_time >= DATE_SUB(NOW(), INTERVAL 40 MINUTE) ORDER BY created_time DESC LIMIT 15")
for r in cur.fetchall():
    print(r["created_time"], r["status"], r["biz_code"], r["request_id"])
conn.close()

# job executor registry
conn2 = pymysql.connect(host="172.17.9.193", user="root", password="Oracle@2018",
                        database="enet_job", charset="utf8mb4",
                        cursorclass=pymysql.cursors.DictCursor)
cur2 = conn2.cursor()
cur2.execute("SELECT id,registry_group,registry_name,registry_value,update_time FROM enet_job_registry")
print("\nregistry:")
for r in cur2.fetchall():
    print(r)
conn2.close()
