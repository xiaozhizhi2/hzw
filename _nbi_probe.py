import requests, time
for u in ('http://172.17.9.194:3000','http://172.17.9.194:3000/'):
    try:
        t=time.time(); r=requests.get(u,timeout=10)
        print(u,r.status_code,'%.2fs'%(time.time()-t),r.text[:100].replace('\n',' '))
    except Exception as e: print(u,'ERR',e)
