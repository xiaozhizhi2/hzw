# -*- coding: utf-8
import pymysql
db=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=db.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT id,name,biz_type,is_deleted,created_time,updated_time FROM mgr_cm_node_biz_object WHERE node_id=%s AND biz_type IN ('eNetSmartpathPath','eNetSmartpathPolicy') ORDER BY created_time",('eccb19cd-9fba-4b2d-a98d-6905ee375a11',))
for r in cur.fetchall():
    print(r['created_time'],'|',r['biz_type'],'|',r['name'],'| del',r['is_deleted'],'| upd',r['updated_time'])
print('--- active subinterfaces / routes ---')
cur.execute("SELECT name,biz_type,is_deleted FROM mgr_cm_node_biz_object WHERE node_id=%s AND (biz_type='InterfaceEthernet' OR biz_type='Route') ORDER BY created_time",('eccb19cd-9fba-4b2d-a98d-6905ee375a11',))
for r in cur.fetchall():
    print(r['biz_type'],r['name'],'del',r['is_deleted'])
