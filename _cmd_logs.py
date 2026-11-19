import requests, json
B='http://172.17.9.194:3000'
SN='0S6M1M1AEXJGA'
for p in (f'/management/v1/nodes/{SN}/command-logs',):
    r=requests.get(B+p,timeout=30)
    print(p,r.status_code)
    try:
        d=r.json()
        print(json.dumps(d,ensure_ascii=False,indent=1)[:4000])
    except Exception as e: print(r.text[:1000])
