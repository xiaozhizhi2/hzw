# -*- coding: utf-8
import pymysql
db=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=db.cursor(pymysql.cursors.DictCursor)
cur.execute("SHOW COLUMNS FROM mgr_cm_node_biz_object LIKE 'created_by'")
print(cur.fetchall())
cur.execute("SELECT COUNT(*) c FROM mgr_cm_node_biz_object WHERE created_by=''")
print('empty-string count:',cur.fetchall())
