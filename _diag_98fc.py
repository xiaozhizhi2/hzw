# -*- coding: utf-8
import pymysql, requests
# request log
db=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=db.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT request_id,description,status FROM cu_request_log WHERE request_id='AT247e3547b'")
print(cur.fetchall())
db.close()
# policy created_by
db=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=db.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT id,name,created_by,updated_by,is_deleted FROM mgr_cm_node_biz_object WHERE node_id='eccb19cd-9fba-4b2d-a98d-6905ee375a11' AND biz_type LIKE '%Smartpath%Policy%' ORDER BY created_time DESC LIMIT 3")
for r in cur.fetchall(): print(r)
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*"}
for x in requests.get(f'{MGR}/config/nodes/eccb19cd-9fba-4b2d-a98d-6905ee375a11/enet-smartpaths/policies',headers=H,timeout=20).json()['rows']:
    print('GET',x['id'],'createdBy=',repr(x.get('createdBy')),'rules=',len(x.get('rules',[])))
