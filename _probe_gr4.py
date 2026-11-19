import requests, json
GR='http://172.17.9.191:9220/enetxus/gr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
r=requests.get(f'{GR}/devices?pageSize=300',headers=H,timeout=30)
rows=r.json()['rows']
for x in rows:
    if x.get('deviceSn') in ('0S6M1M1AEXJGA','0S6N8W23YXJ5N','0NW5QZWQK61BY'):
        print('===',x['deviceSn'],x['state'],x['provisioningState'])
        print('config:',json.dumps(x.get('config'),ensure_ascii=False)[:400])
        snap=x.get('deviceInfoSnapshot')
        print('snapshot keys:',list(snap.keys()) if isinstance(snap,dict) else snap)
