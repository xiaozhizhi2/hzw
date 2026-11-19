# -*- coding: utf-8
import requests, time
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*","Content-Type":"application/json"}
node='394cd95a-3ab3-46be-8e93-dd136915b53a'
for r in requests.get(f'{MGR}/config/nodes/{node}/routes',headers=H,timeout=20).json()['rows']:
    print('route',[rt['route'] for rt in r['routes']])
keep={'eth1_7','eth1_14','eth1_188','eth1_2102'}
for b in requests.get(f'{MGR}/config/nodes/{node}/qos/shaper-policies/bindings',headers=H,timeout=20).json()['rows']:
    requests.delete(f'{MGR}/config/nodes/{node}/qos/shaper-policies/bindings/{b["id"]}',headers=H,timeout=60)
for s in requests.get(f'{MGR}/config/nodes/{node}/qos/shaper-policies',headers=H,timeout=20).json()['rows']:
    if not any(s['name'].startswith(k) for k in keep):
        print('del shaper',s['name'],requests.delete(f'{MGR}/config/nodes/{node}/qos/shaper-policies/{s["id"]}',headers=H,timeout=60).status_code)
time.sleep(2)
print('shapers now',[s['name'] for s in requests.get(f'{MGR}/config/nodes/{node}/qos/shaper-policies',headers=H,timeout=20).json()['rows']])
