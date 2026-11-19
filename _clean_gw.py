# -*- coding: utf-8
import requests
BASE='http://172.17.9.192:9205/enetxus/mgr/v2'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
   "OrganizationId":"*","Content-Type":"application/json"}
GW='394cd95a-3ab3-46be-8e93-dd136915b53a'
ref_shapers={'eth1_100-Rate-out','eth1_123-Rate-out','eth1_14-Rate-in','eth1_14-Rate-out',
 'eth1_1400-Rate-in','eth1_1400-Rate-out','eth1_1401-Rate-in','eth1_1401-Rate-out',
 'eth1_15-Rate-in','eth1_15-Rate-out','eth1_188-Rate-out','eth1_199-Rate-out',
 'eth1_2102-Rate-in','eth1_2102-Rate-out','eth1_234-Rate-out','eth1_345-Rate-out',
 'eth1_6-Rate-in','eth1_6-Rate-out','eth1_7-Rate-in','eth1_7-Rate-out',
 'eth1_80-Rate-in','eth1_80-Rate-out','eth1_81-Rate-in','eth1_81-Rate-out',
 'htun0-Rate-out','htun1-Rate-out','vtun0-Rate-out'}
def rows(p):
    return requests.get(f'{BASE}/config/nodes/{GW}/{p}',headers=H,timeout=30).json()['rows']

ethers=rows('interfaces/ethernets')
sub=next(e for e in ethers if e['name']=='eth1.3001')
bindings=rows('qos/shaper-policies/bindings')
b3001=[b for b in bindings if 'eth1.3001' in b['name']]
for b in b3001:
    print('del binding',requests.delete(f"{BASE}/config/nodes/{GW}/qos/shaper-policies/bindings/{b['id']}",headers=H,timeout=60).status_code)
print('del subintf',requests.delete(f"{BASE}/config/nodes/{GW}/interfaces/ethernets/{sub['id']}",headers=H,timeout=60).status_code)

shapers=rows('qos/shaper-policies')
for s in shapers:
    if s['name'] not in ref_shapers:
        print('del shaper',s['name'],requests.delete(f"{BASE}/config/nodes/{GW}/qos/shaper-policies/{s['id']}",headers=H,timeout=60).status_code)
