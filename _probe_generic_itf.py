import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
GW='394cd95a-3ab3-46be-8e93-dd136915b53a'
r=requests.get(f'{MGR}/config/nodes/{GW}/interfaces',headers=H,timeout=30)
print(r.status_code, r.text[:600])
