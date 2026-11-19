import requests
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
for q in ['ipaddress=172.17.12.26','ipaddress=172.17.12.26/32','ipaddress=172.17.12.26&pageSize=100']:
    r=requests.get(f'{MGR}/nodes/exploration?{q}',headers=H,timeout=20)
    print(q,r.status_code,r.text[:400])
