import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
r=requests.get(f'{MGR}/fabric/pops?pageSize=100',headers=H,timeout=30)
d=r.json()
print('total',d.get('total'))
for x in d['rows']:
    print(json.dumps(x,ensure_ascii=False)[:500])
