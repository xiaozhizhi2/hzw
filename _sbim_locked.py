# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_mgr",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT id,operate_type,status,device_id,service_object,retry_quantity,description,created_time,is_deleted FROM mgr_sbim_operation WHERE status IN ('Locked','Waiting') ORDER BY created_time")
for r in cur.fetchall():
    print(r['operate_type'],r['status'],r['device_id'],r['service_object'],'retry=',r['retry_quantity'],'del=',r['is_deleted'],r['created_time'])
    print('   ',r['description'])
c.close()
