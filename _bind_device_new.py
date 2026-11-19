import requests, time
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
NEW='eccb19cd-9fba-4b2d-a98d-6905ee375a11'
DEV='8fa29f13-f885-435b-bdb4-98aaa61a612e'
body=[{'id':NEW,'resetConfig':False,'deviceId':DEV}]
r=requests.post(MGR+'/nodes/device-binding',json=body,headers=H,timeout=60)
print('bind:',r.status_code,r.text[:300])
for i in range(12):
    time.sleep(5)
    r=requests.get(f'{MGR}/nodes/{NEW}',headers=H,timeout=20)
    d=r.json()
    print(i,d.get('syncState'),d.get('bindState'),d.get('onlineState'),d.get('serviceState'))
