import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
for nm,ip in [('ref','172.17.12.15'),('my','172.17.12.26')]:
    d=requests.get(f'{MGR}/nodes/exploration',headers=H,params={'ipaddress':ip,'pageNum':1,'pageSize':10},timeout=20).json()
    print('===',nm); print(json.dumps(d['rows'][0],ensure_ascii=False,indent=1))
