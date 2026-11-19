# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_mgr",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
for node in ('eccb19cd-9fba-4b2d-a98d-6905ee375a11','394cd95a-3ab3-46be-8e93-dd136915b53a'):
    print('====',node)
    cur.execute("""SELECT biz_type,name,is_deleted,created_time FROM mgr_cm_node_biz_object
     WHERE node_id=%s AND (name LIKE '%3060%' OR name LIKE '%9060%' OR created_time>'2026-11-17 04:25:00')
     ORDER BY created_time""",(node,))
    for r in cur.fetchall(): print(r['biz_type'],r['name'],'del=',r['is_deleted'],r['created_time'])
c.close()
