# -*- coding: utf-8
import pymysql
conn=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",
                     database="enet_cu_sdwan",charset="utf8mb4")
cur=conn.cursor()
# 最近的 add 失败/回滚记录（含重复 VPN 102 与回滚）
cur.execute("""SELECT request_id,biz_code,description,status,created_time FROM cu_request_log
 WHERE biz_code IN ('IO_AddShareBOXRes','IO_AddBOXRes') AND created_time >= '2026-11-16 00:00:00'
 ORDER BY id DESC LIMIT 20""")
for r in cur.fetchall(): print(r)
conn.close()
