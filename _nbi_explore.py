import requests
B='http://172.17.9.194:3000'
paths=['/health','/status','/api','/api/v1','/restconf','/restconf/operational','/restconf/data','/config','/running','/api/running','/commit','/api/status','/yang','/metrics','/info']
for p in paths:
    try:
        r=requests.get(B+p,timeout=8)
        print(p,r.status_code,r.text[:80].replace('\n',' '))
    except Exception as e: print(p,'ERR',str(e)[:50])
