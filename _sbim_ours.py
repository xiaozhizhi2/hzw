# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_mgr",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
for dev in ('8fa29f13-f885-435b-bdb4-98aaa61a612e','9dcd57c0-762f-4ad7-9675-4ea529cf8263'):
    cur.execute("SELECT operate_type,status,service_object,retry_quantity,description,created_time,is_deleted FROM mgr_sbim_operation WHERE device_id=%s ORDER BY created_time DESC LIMIT 8",(dev,))
    print('=== DEV',dev)
    for r in cur.fetchall():
        print(r['operate_type'],r['status'],r['service_object'],'retry=',r['retry_quantity'],'del=',r['is_deleted'],r['created_time'])
        print('   ',r['description'])
c.close()
