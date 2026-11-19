# -*- coding: utf-8
import requests
BASE='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
   "OrganizationId":"*","Content-Type":"application/json"}
NODE='eccb19cd-9fba-4b2d-a98d-6905ee375a11'
cands=['qos-shaper','qos-shapers','shapers','shaper','qos','qos/shaper','qos-shapers/list',
       'traffic-policies','qos/shapers/list','rate-limit','qos-rate']
for p in cands:
    rr=requests.get(f'{BASE}/config/nodes/{NODE}/{p}',headers=H,timeout=15)
    if rr.status_code==200:
        print('HIT',rr.status_code,p,rr.text[:600])
    else:
        print(rr.status_code,p)
