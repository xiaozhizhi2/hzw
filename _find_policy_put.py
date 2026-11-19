# -*- coding: utf-8
import pymysql
db=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=db.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT http_url,http_method,result,message,created_time FROM mgr_operation_log WHERE object_id='eccb19cd-9fba-4b2d-a98d-6905ee375a11' AND http_url LIKE '%smartpaths%' ORDER BY created_time DESC LIMIT 15")
for r in cur.fetchall():
    print(r['created_time'],r['http_method'],r['result'],r['message'])
    print('   ',r['http_url'].split('/mgr/v2')[1])
