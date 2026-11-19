# -*- coding: utf-8
import pymysql, requests
c=pymysql.connect(host="172.17.9.193",user="root",password="Oracle@2018",database="enet_cu_sdwan",charset="utf8mb4")
cur=c.cursor(pymysql.cursors.DictCursor)
cur.execute("SELECT request_id,biz_code,status,description FROM cu_request_log WHERE request_id IN ('ATb77359871','AT183d0a496')")
for r in cur.fetchall(): print(r['request_id'],r['status'],r['description'])
c.close()
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
for url in ['http://172.17.9.192:9205/enetxus/mgr/v2/monitor/dashboard/nodes','http://172.17.9.192:9205/enetxus/mgr/v2/nodes?limit=1']:
    try:
        r=requests.get(url,headers=H,timeout=20); print(r.status_code, r.text[:150])
    except Exception as e: print('ERR',url,e)
