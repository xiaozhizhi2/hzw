# -*- coding: utf-8
import pymysql
# cpegw node state
db=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=db.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT id,name,state,service_state,binding_state FROM mgr_cm_node WHERE id='394cd95a-3ab3-46be-8e93-dd136915b53a'")
print('cpegw node:',cur.fetchone())
# failed request task_info
db2=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
c2=db2.cursor(pymysql.cursors.DictCursor)
c2.execute("SELECT task_info,request_param FROM cu_request_log WHERE request_id='AT37a2cbea6'")
r=c2.fetchone()
print('task_info:',r['task_info'])
print('request_param:',r['request_param'])
