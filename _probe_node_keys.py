import requests
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
d=requests.get(f'{MGR}/nodes/394cd95a-3ab3-46be-8e93-dd136915b53a',headers=H,timeout=30).json()
print(sorted(d.keys()))
