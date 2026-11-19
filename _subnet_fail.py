# -*- coding: utf-8
import pymysql
db=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_cu_sdwan',charset='utf8mb4')
cur=db.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT request_id,biz_type,sub_action,description,status,created_time FROM cu_request_log WHERE request_id='AT7aa8a7ca0'")
for r in cur.fetchall(): print(r)
print('--- recent policies/paths on cpe01 ---')
import requests
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*"}
node='eccb19cd-9fba-4b2d-a98d-6905ee375a11'
for p in ['enet-smartpaths/paths','enet-smartpaths/policies']:
    for x in requests.get(f'{MGR}/config/nodes/{node}/{p}',headers=H,timeout=20).json()['rows']:
        print(p, x.get('name'), x.get('id'), 'rules=',len(x.get('rules',[])) if 'rules' in x else '')
