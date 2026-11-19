# -*- coding: utf-8
import requests, time, pymysql
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*","Content-Type":"application/json"}
node='394cd95a-3ab3-46be-8e93-dd136915b53a'
r=requests.post(f'{MGR}/config/nodes/{node}/synchronization',headers=H,json={"additionalInfo":None},timeout=60)
print('sync resp',r.status_code,r.text[:200])
time.sleep(18)
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_mgr",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT http_url,result,message,created_time FROM mgr_operation_log WHERE http_url LIKE %s ORDER BY id DESC LIMIT 3",('%synchronization%',))
for x in cur.fetchall(): print(x)
c.close()
print('state',requests.get(f'{MGR}/nodes/{node}',headers=H,timeout=20).json().get('syncState'))
