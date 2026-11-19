import requests
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
r=requests.get(f'{MGR}/nodes/exploration?ipaddress=172.17.12.26&pageSize=100',headers=H,timeout=30)
print(r.status_code,r.text[:800])
