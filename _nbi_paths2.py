import requests
B='http://172.17.9.194:3000'
bases=['/api/config','/api/v1/config','/restconf/data','/config/data','/api/data','/data','/api','/v1','/agent/config','/cbc/config','/nbi/config']
tail='/system/host-name'
for b in bases:
    for p in (b,b+tail):
        try:
            r=requests.get(B+p,timeout=8)
            print(p,r.status_code,r.text[:70].replace('\n',' '))
        except Exception as e: print(p,'ERR',str(e)[:40])
