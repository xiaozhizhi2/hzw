import requests
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
for q in ['q=172.17.12.26','q=172.17.12.26&pageNum=1&pageSize=100']:
    r=requests.get(f'{MGR}/nodes?{q}',headers=H,timeout=20)
    d=r.json()
    print(q,'total',d.get('total'),[x.get('name') for x in d.get('rows',[])])
