# -*- coding: utf-8
import pymysql
# 缺陷2：mgr 审计列实际存储情况
conn=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",
                     database="enet_mgr",charset="utf8mb4")
cur=conn.cursor()
cur.execute("""SELECT id,name,biz_type,created_by,updated_by FROM mgr_cm_node_biz_object
 WHERE node_id='eccb19cd-9fba-4b2d-a98d-6905ee375a11' AND is_deleted=0
 ORDER BY created_time DESC LIMIT 12""")
print('=== cpe01 当前 biz_object 审计列 ===')
for r in cur.fetchall(): print(r)
conn.close()
