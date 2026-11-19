import requests
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
for q in ['172.17.12.26','172.17.12.15']:
    r=requests.get(f'{MGR}/nodes',headers=H,params={'q':q,'pageNum':1,'pageSize':10},timeout=20)
    d=r.json(); print(q,'total',d.get('total'),[(x.get('name'),x.get('id')) for x in d.get('rows',[])])
