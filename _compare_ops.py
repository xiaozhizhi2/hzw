# -*- coding: utf-8 -*-
import pymysql, json
# 1) 取卡0与成功add的 task_info
conn = pymysql.connect(host="172.17.9.193", user="root", password="Oracle@2018",
                       database="enet_cu_sdwan", charset="utf8mb4",
                       cursorclass=pymysql.cursors.DictCursor)
cur = conn.cursor()
cur.execute("SELECT request_id,status,task_info FROM cu_request_log WHERE request_id IN %s",
            (("AT4e32632f2", "AT0b51f130a"),))
rows = cur.fetchall()
info = {}
for r in rows:
    info[r["request_id"]] = json.loads(r["task_info"] or "[]")
    print(r["request_id"], "status=", r["status"], "task_info=", info[r["request_id"]])
conn.close()

# 2) 查这些 operation 的完整类型/状态
allids = [x for v in info.values() for x in v]
conn2 = pymysql.connect(host="172.17.9.193", user="root", password="Oracle@2018",
                        database="enet_mgr", charset="utf8mb4",
                        cursorclass=pymysql.cursors.DictCursor)
cur2 = conn2.cursor()
cur2.execute("SELECT id,operate_type,service,status,device_id FROM mgr_sbim_operation WHERE id IN %s",
             (allids,))
ops = {r["id"]: r for r in cur2.fetchall()}
conn2.close()
for rid, ids in info.items():
    print("\n====", rid, "====")
    for i in ids:
        r = ops.get(i)
        print(" ", r["operate_type"], r["service"], r["status"], r["device_id"][:8] if r else None)
