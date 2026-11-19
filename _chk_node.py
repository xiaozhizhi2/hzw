# -*- coding: utf-8
import pymysql
c=pymysql.connect(host='172.17.9.193',port=3306,user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SHOW COLUMNS FROM mgr_cm_node")
print([x['Field'] for x in cur.fetchall()])
cur.execute("SELECT * FROM mgr_cm_node WHERE id=%s",('eccb19cd-9fba-4b2d-a98d-6905ee375a11',))
r=cur.fetchone()
for k in r:
    if r[k] not in (None,''): print(k,'=',r[k])
c.close()
