import requests
base='http://172.17.9.194:3000'
for p in ['/','/health','/api','/api/v1','/swagger-ui.html','/v3/api-docs','/openapi.json','/nodes','/devices']:
    try:
        r=requests.get(base+p,timeout=5)
        print(p,r.status_code,r.text[:120].replace('\n',' '))
    except Exception as e:
        print(p,'ERR',str(e)[:50])
