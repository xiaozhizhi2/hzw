import requests, time
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
NEW='eccb19cd-9fba-4b2d-a98d-6905ee375a11'
r=requests.post(f'{MGR}/config/nodes/{NEW}/synchronization',headers=H,json={'additionalInfo':None},timeout=60)
print('sync trigger:',r.status_code,r.text[:300])
for i in range(24):
    time.sleep(5)
    r=requests.get(f'{MGR}/nodes/{NEW}',headers=H,timeout=20)
    d=r.json()
    print(i,d.get('syncState'),d.get('bindState'),d.get('onlineState'))
    if d.get('syncState')=='Synchronized': break
