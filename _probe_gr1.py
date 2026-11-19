import requests
GR='http://172.17.9.191:9220/enetxus/gr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
r=requests.get(f'{GR}/platforms?pageSize=200',headers=H,timeout=30)
rows=r.json()['rows']
print('total',r.json().get('total'))
for x in rows:
    blob=str(x)
    if '172.17.12.2' in blob or x.get('serialNumber') in ('0S6M1M1AEXJGA','0S6N8W23YXJ5N','0NW5QZWQK61BY'):
        print(x.get('serialNumber'),x.get('name'),'mgmt=',x.get('managementIp') or x.get('mgmtIp'),'state=',x.get('state'))
