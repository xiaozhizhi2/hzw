import requests, time
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
for name,u in [('cu-sdwan','http://172.17.9.192:9213/enetxus/cu-sdwan/v2/sharedbox/resultquery'),
               ('mgr','http://172.17.9.192:9205/enetxus/mgr/v2/nodes'),
               ('gr','http://172.17.9.191:9220/enetxus/gr/v2/')]:
    try:
        t=time.time(); r=requests.get(u,headers=H,timeout=10)
        print(name,r.status_code,'%.2fs'%(time.time()-t),r.text[:80].replace('\n',' '))
    except Exception as e:
        print(name,'ERR',e)
