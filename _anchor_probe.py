import requests
B='http://172.17.9.194:3000'
for p in ('/management/v1/health','/management/v1/info','/management/v1/nodes/connection-info','/management/v1/nodes/commissions'):
    try:
        r=requests.get(B+p,timeout=10)
        print(p,r.status_code,r.text[:300].replace('\n',' '))
    except Exception as e: print(p,'ERR',str(e)[:50])
