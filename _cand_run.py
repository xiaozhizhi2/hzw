import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
N='01df4d8e-e4c7-4660-96c8-bd04c07ff963'
for kind in ('candidate','running'):
    r=requests.get(f'{MGR}/config/nodes/{N}/{kind}',headers=H,timeout=30)
    print(kind,r.status_code,len(r.text))
    if r.status_code==200:
        d=r.json()
        print('  keys:',list(d.keys())[:12])
