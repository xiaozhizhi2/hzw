import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
node='394cd95a-3ab3-46be-8e93-dd136915b53a'
r=requests.get(f'{MGR}/config/nodes/{node}/interfaces/ethernets',headers=H,timeout=30)
print(type(r.json()), r.text[:300])
