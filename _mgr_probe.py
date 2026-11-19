# -*- coding: utf-8
import requests, time
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
for path in ('nodes?limit=1','monitor/dashboard/nodes'):
    t0=time.time()
    try:
        r=requests.get('http://172.17.9.192:9205/enetxus/mgr/v2/'+path,headers=H,timeout=25)
        print(path,r.status_code,'%.1fs'%(time.time()-t0),r.text[:100])
    except Exception as e:
        print(path,'ERR %.1fs'%(time.time()-t0),str(e)[:120])
