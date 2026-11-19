import requests
B='http://172.17.9.194:3000'
for q in ('','?lines=100','?size=100'):
    r=requests.get(B+'/management/v1/logs'+q,timeout=30)
    print(q,r.status_code,r.text[:300])
