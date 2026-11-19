import requests
base='http://172.17.9.192:9213/enetxus/cu-sdwan/v2'
for p in ['/','/internal','/internal/job','/internal/job/share-box','/error','/actuator','/actuator/health','/swagger-ui.html','/v3/api-docs']:
    try:
        r=requests.get(base+p,timeout=8)
        print(p,r.status_code,r.text[:100].replace('\n',' '))
    except Exception as e: print(p,'ERR',str(e)[:50])
