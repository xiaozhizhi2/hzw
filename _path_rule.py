import pymysql, json
c=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT id,name,biz_type,is_deleted,created_time,updated_time,updated_by FROM mgr_cm_node_biz_object WHERE node_id=%s ORDER BY created_time,id",('eccb19cd-9fba-4b2d-a98d-6905ee375a11',))
for r in cur.fetchall():
    print(r['created_time'],'|',r['biz_type'],'|',r['name'],'| del',r['is_deleted'],'| upd',r['updated_time'],'by',r['updated_by'])
