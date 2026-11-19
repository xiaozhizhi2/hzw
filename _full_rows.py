import pymysql, json
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=c.cursor()
cur.execute("SELECT * FROM cu_request_log WHERE request_id IN ('ATe3c9941a5','ATc6b6f7469')")
cols=[d[0] for d in cur.description]
for r in cur.fetchall():
    d=dict(zip(cols,r))
    print('====',d['request_id'],'biz_type=',d['biz_type'],'sub_action=',d['sub_action'],'status=',d['status'])
    print('  task_info=',d['task_info'])
    print('  object_id=',d['object_id'])
    print('  pub=',d['request_pub_info'])
c.close()
