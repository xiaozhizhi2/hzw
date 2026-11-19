import requests, json
B='http://172.17.9.194:3000'
for p in ('/management/v1/health','/management/v1/info'):
    r=requests.get(B+p,timeout=20); print(p,r.status_code,r.text[:200])
r=requests.get(B+'/management/v1/nodes/connection-info',timeout=30)
print('conn',r.status_code)
d=r.json()
rows=d if isinstance(d,list) else d.get('rows',d)
import json as j
s=j.dumps(d,ensure_ascii=False)
print(s[:1200])
