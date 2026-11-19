import pymysql, json
c=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_cu_sdwan')
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("select id,serial_num,cust_vpn_id,status,is_deleted,created_time from cu_cpe_vpn where is_deleted=0")
print('=== cu_cpe_vpn active'); 
for r in cur.fetchall(): print(json.dumps(r,ensure_ascii=False,default=str))
cur.execute("select request_id,biz_code,sub_action,status,description,created_time from cu_request_log where request_id in ('ATc6b6f7469','AT8bc93a75d','ATe3c9941a5')")
print('=== stuck requests')
for r in cur.fetchall(): print(json.dumps(r,ensure_ascii=False,default=str))
