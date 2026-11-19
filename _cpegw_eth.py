import requests, json
M='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
node='394cd95a-3ab3-46be-8e93-dd136915b53a'
r=requests.get(f'{M}/config/nodes/{node}/interfaces/ethernets',headers=H,timeout=30)
d=r.json()
for row in d['rows']:
    print(row.get('id'),row.get('name'),row.get('ifName'),row.get('vlanId'),row.get('address'),row.get('type'),row.get('parentId'))
