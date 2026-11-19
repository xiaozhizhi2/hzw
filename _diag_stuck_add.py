# -*- coding: utf-8 -*-
import pymysql
conn = pymysql.connect(host="172.17.9.193", user="root", password="Oracle@2018",
                       database="enet_cu_sdwan", charset="utf8mb4",
                       cursorclass=pymysql.cursors.DictCursor)
cur = conn.cursor()
cur.execute("SELECT request_id,biz_code,sub_action,object_id,task_info,status,description,"
            "created_time FROM cu_request_log WHERE request_id=%s", ("AT4e32632f2",))
r = cur.fetchone()
if r:
    for k, v in r.items():
        print(k, "=", (str(v)[:300] if v else v))
conn.close()
