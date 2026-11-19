# -*- coding: utf-8
import pymysql, json
db=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=db.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT id,operate_type,service,service_object,obj_id,status,created_time FROM mgr_sbim_operation WHERE device_id='8fa29f13-f885-435b-bdb4-98aaa61a612e' ORDER BY created_time DESC LIMIT 12")
for r in cur.fetchall():
    print(r['created_time'],r['status'],r['operate_type'],r['service'],r['service_object'],r['obj_id'])
