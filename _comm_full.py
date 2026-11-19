import requests, json
B='http://172.17.9.194:3000'
SN='0S6M1M1AEXJGA'
r=requests.get(f'{B}/management/v1/nodes/{SN}/commissions',timeout=30)
print(json.dumps(r.json(),ensure_ascii=False,indent=1))
