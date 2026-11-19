import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
for ip in ['172.17.12.26','172.17.12.15']:
    r=requests.get(f'{MGR}/nodes/exploration',headers=H,params={'ipaddress':ip,'pageNum':1,'pageSize':10},timeout=30)
    d=r.json()
    rows=d.get('rows') or d.get('data') or []
    print('===',ip)
    if rows: print(json.dumps(rows[0],ensure_ascii=False,indent=1)[:1500])
