# -*- coding: utf-8
import pymysql, requests, json
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT task_info,request_param FROM cu_request_log WHERE request_id='ATbb55080ec'")
r=cur.fetchone(); print('task_info=',r['task_info']); print('param=',r['request_param'])
c.close()
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*"}
for n in ('eccb19cd-9fba-4b2d-a98d-6905ee375a11','394cd95a-3ab3-46be-8e93-dd136915b53a'):
    st=requests.get(f'{MGR}/nodes/{n}',headers=H,timeout=20).json().get('syncState')
    rt=requests.get(f'{MGR}/config/nodes/{n}/routes',headers=H,timeout=20).json()['rows']
    sp=requests.get(f'{MGR}/config/nodes/{n}/qos/shaper-policies',headers=H,timeout=20).json()['rows']
    print(n,st,'routes=',len(rt),'shapers=',[x['name'] for x in sp])
