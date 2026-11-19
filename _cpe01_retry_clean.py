# -*- coding: utf-8
import requests, time
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
node='eccb19cd-9fba-4b2d-a98d-6905ee375a11'
for k in range(8):
    n=requests.get(f'http://172.17.9.192:9205/enetxus/mgr/v2/nodes/{node}',headers=H,timeout=20).json()
    print('sync',n['syncState'])
    if n['syncState']=='Synchronized': break
    time.sleep(6)
# list shapers & routes and delete with error body
r=requests.get(f'http://172.17.9.192:9205/enetxus/mgr/v2/config/nodes/{node}/qos/shaper-policies',headers=H,timeout=30)
for s in r.json()['rows']:
    d=requests.delete(f'http://172.17.9.192:9205/enetxus/mgr/v2/config/nodes/{node}/qos/shaper-policies/{s["id"]}',headers=H,timeout=30)
    print('del shaper',s['name'],d.status_code,d.text[:200])
r=requests.get(f'http://172.17.9.192:9205/enetxus/mgr/v2/config/nodes/{node}/routes',headers=H,timeout=30)
for rt in r.json()['rows']:
    d=requests.delete(f'http://172.17.9.192:9205/enetxus/mgr/v2/config/nodes/{node}/routes/{rt["id"]}',headers=H,timeout=30)
    print('del route',rt['id'],d.status_code,d.text[:200])
