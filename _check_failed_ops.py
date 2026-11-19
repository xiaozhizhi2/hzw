# -*- coding: utf-8 -*-
import pymysql, json
conn = pymysql.connect(host="172.17.9.193", user="root", password="Oracle@2018",
                       database="enet_cu_sdwan", charset="utf8mb4",
                       cursorclass=pymysql.cursors.DictCursor)
cur = conn.cursor()
# 取几个 status=3 的 add/delete
cur.execute("SELECT request_id,status,task_info,description FROM cu_request_log "
            "WHERE status=3 AND biz_code IN ('IO_AddShareBOXRes','IO_DelShareBOXRes') "
            "ORDER BY created_time DESC LIMIT 4")
failed = cur.fetchall()
conn.close()

allids = []
meta = {}
for r in failed:
    ids = json.loads(r["task_info"] or "[]")
    meta[r["request_id"]] = ids
    allids += ids
    print(r["request_id"], "task_info=", ids, "desc=", str(r["description"])[:60])

if allids:
    conn2 = pymysql.connect(host="172.17.9.193", user="root", password="Oracle@2018",
                            database="enet_mgr", charset="utf8mb4",
                            cursorclass=pymysql.cursors.DictCursor)
    cur2 = conn2.cursor()
    cur2.execute("SELECT id,operate_type,status FROM mgr_sbim_operation WHERE id IN %s",
                 (allids,))
    ops = {r["id"]: r for r in cur2.fetchall()}
    conn2.close()
    for rid, ids in meta.items():
        print("\n", rid)
        for i in ids:
            r = ops.get(i)
            print("   ", r["operate_type"] if r else "MISSING", r["status"] if r else "")
