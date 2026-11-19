import requests, json
GR='http://172.17.9.191:9220/enetxus/gr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
r=requests.get(f'{GR}/devices?pageSize=300',headers=H,timeout=30)
rows=r.json()['rows']
print('total',r.json().get('total'))
sample=rows[0]
print('keys:',list(sample.keys()))
for x in rows:
    sn=x.get('serialNum')
    if sn in ('0S6M1M1AEXJGA','0S6N8W23YXJ5N','0NW5QZWQK61BY'):
        print(sn,{k:v for k,v in x.items() if k in ('name','hostName','ipAddress','managementIp','state','status','organizationId')})
