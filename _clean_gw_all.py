# -*- coding: utf-8
import requests, time
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*","Content-Type":"application/json"}
node='394cd95a-3ab3-46be-8e93-dd136915b53a'
for b in requests.get(f'{MGR}/config/nodes/{node}/qos/shaper-policies/bindings',headers=H,timeout=20).json()['rows']:
    requests.delete(f'{MGR}/config/nodes/{node}/qos/shaper-policies/bindings/{b["id"]}',headers=H,timeout=60)
for s in requests.get(f'{MGR}/config/nodes/{node}/qos/shaper-policies',headers=H,timeout=20).json()['rows']:
    print('shaper',s['name'],requests.delete(f'{MGR}/config/nodes/{node}/qos/shaper-policies/{s["id"]}',headers=H,timeout=60).status_code)
for r in requests.get(f'{MGR}/config/nodes/{node}/routes',headers=H,timeout=20).json()['rows']:
    print('route',requests.delete(f'{MGR}/config/nodes/{node}/routes/{r["id"]}',headers=H,timeout=60).status_code)
time.sleep(2)
print('routes',[r['id'] for r in requests.get(f'{MGR}/config/nodes/{node}/routes',headers=H,timeout=20).json()['rows']])
print('shapers',[s['name'] for s in requests.get(f'{MGR}/config/nodes/{node}/qos/shaper-policies',headers=H,timeout=20).json()['rows']])
