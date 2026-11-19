import requests, json
GR='http://172.17.9.191:9220/enetxus/gr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
r=requests.get(f'{GR}/platforms?pageSize=200',headers=H,timeout=30)
rows=r.json()['rows']
print(json.dumps(rows[0],ensure_ascii=False,indent=1)[:1200])
print('--- keys & serials ---')
for x in rows: print(x.get('serialNum'),x.get('hostName'),x.get('ipAddress'))
