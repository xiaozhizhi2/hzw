import requests, json
GR='http://172.17.9.191:9220/enetxus/gr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
for sn in ['0S6N8W23YXJ5N','0NW5QZWQK61BY']:
    r=requests.get(f'{GR}/devices',headers=H,params={'q':sn,'pageNum':1,'pageSize':10},timeout=30)
    print('===',sn,r.status_code)
    d=r.json()
    for row in d.get('rows',[]):
        print(json.dumps({k:row.get(k) for k in ('id','name','serialNumber','state','status','organizationId','deviceState')},ensure_ascii=False))
