import requests
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
r=requests.get(f'{MGR}/nodes',headers=H,params={'organizationId':'695d02da-e695-469d-b193-ad71e281484c','pageNum':1,'pageSize':50},timeout=30)
d=r.json()
print('total',d.get('total'))
for row in d.get('rows',[]):
    print(row.get('name'),row.get('id'),row.get('ipAddresses'),row.get('onlineState'),row.get('bindState'))
