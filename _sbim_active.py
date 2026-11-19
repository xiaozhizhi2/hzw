# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_mgr",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT operate_type,status,device_id,service_object,retry_quantity,description,created_time FROM mgr_sbim_operation WHERE is_deleted=0 ORDER BY created_time")
rows=cur.fetchall()
print('active count',len(rows))
for r in rows:
    print(r['operate_type'],r['status'],'dev=',r['device_id'],r['service_object'],'retry=',r['retry_quantity'],r['created_time'])
    print('   ',r['description'])
c.close()
