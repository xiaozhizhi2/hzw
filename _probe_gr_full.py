import requests, json
GR='http://172.17.9.191:9220/enetxus/gr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
for sn in ['0S6N8W23YXJ5N','0NW5QZWQK61BY']:
    r=requests.get(f'{GR}/devices',headers=H,params={'q':sn,'pageNum':1,'pageSize':10},timeout=30)
    print('===',sn)
    for row in r.json().get('rows',[]):
        print(json.dumps(row,ensure_ascii=False,indent=1)[:1500])
