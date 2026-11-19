import pymysql, json
c=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_mgr')
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("""select id,operation_type,operation_source,status,retry_count,error_message,created_time
 from mgr_sbim_operation where device_id='90746bde-f9ad-43b7-9b17-a1880beee3cc' order by created_time""")
for r in cur.fetchall(): print(json.dumps(r,ensure_ascii=False,default=str))
