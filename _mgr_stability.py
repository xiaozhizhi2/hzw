# -*- coding: utf-8
import requests, time
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
ok=0
for i in range(6):
    t0=time.time()
    try:
        r=requests.get('http://172.17.9.192:9205/enetxus/mgr/v2/nodes?limit=1',headers=H,timeout=20)
        dt=time.time()-t0; print(i,r.status_code,'%.1fs'%dt); ok+= r.status_code==200
    except Exception as e:
        print(i,'ERR',str(e)[:80])
    time.sleep(3)
print('stable:',ok==6)
