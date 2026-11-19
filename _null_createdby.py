# -*- coding: utf-8
import pymysql, requests
db=pymysql.connect(host='172.17.9.193',user='root',password='Oracle@2018',database='enet_mgr',charset='utf8mb4')
cur=db.cursor()
cur.execute("UPDATE mgr_cm_node_biz_object SET created_by=NULL, updated_by=NULL WHERE id='99fd5477-bd69-4d09-bb06-4062716fbba5'")
db.commit()
print('updated rows',cur.rowcount)
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*"}
pol=next(x for x in requests.get(f'{MGR}/config/nodes/eccb19cd-9fba-4b2d-a98d-6905ee375a11/enet-smartpaths/policies',headers=H,timeout=20).json()['rows'] if x['id']=='99fd5477-bd69-4d09-bb06-4062716fbba5')
print('GET createdBy=',pol.get('createdBy'),'updatedBy=',pol.get('updatedBy'))
