# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("""SELECT biz_code,status,COUNT(*) n FROM cu_request_log
 WHERE created_time BETWEEN '2026-11-16 10:50:00' AND '2026-11-16 11:30:00' GROUP BY biz_code,status ORDER BY biz_code,status""")
for r in cur.fetchall(): print(r)
print('--- 11-16 delete rows ---')
cur.execute("""SELECT request_id,status,description,created_time FROM cu_request_log
 WHERE biz_code='IO_DelShareBOXRes' AND created_time BETWEEN '2026-11-16 10:50:00' AND '2026-11-16 11:30:00'""")
for r in cur.fetchall(): print(r)
c.close()
