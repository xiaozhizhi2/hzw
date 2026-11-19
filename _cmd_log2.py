import requests, json
B='http://172.17.9.194:3000'
SN='0S6M1M1AEXJGA'
for cid in ('75875bec-ed9b-42ef-985f-937aafa6918c','d43c03b8-cb08-441c-b04e-f737a5949463'):
    r=requests.get(f'{B}/management/v1/nodes/{SN}/command-logs/{cid}',timeout=30)
    print(cid,r.status_code)
    print(json.dumps(r.json(),ensure_ascii=False,indent=1)[:3500] if r.status_code==200 else r.text[:200])
