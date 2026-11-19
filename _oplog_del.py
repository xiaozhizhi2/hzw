# -*- coding: utf-8
import pymysql
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_mgr",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("""SELECT http_method,http_url,object_name,result,message,created_time FROM mgr_operation_log
 WHERE created_time BETWEEN '2026-11-17 04:13:00' AND '2026-11-17 04:14:30' ORDER BY id""")
for r in cur.fetchall():
    print(r['created_time'],r['http_method'],r['http_url'][:70],'obj=',r['object_name'],'result=',r['result'],'msg=',str(r['message'])[:80])
c.close()
