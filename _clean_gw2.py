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
def code(r): return r.status_code
# 1) binding
print('binding',code(requests.delete(f"{BASE}/config/nodes/{GW}/qos/shaper-policies/bindings/700afb28-eeb0-444c-824a-4445f26eaf95",headers=H,timeout=60)))
# 2) subinterface
print('subintf',code(requests.delete(f"{BASE}/config/nodes/{GW}/interfaces/ethernets/9d3c0fc6-77f9-4794-be5a-0d75c8a5d417",headers=H,timeout=60)))
# 3) test shapers
sh=requests.get(f'{BASE}/config/nodes/{GW}/qos/shaper-policies',headers=H,timeout=30).json()['rows']
for s in sh:
    if s['name'] not in ref_shapers:
        print('shaper',s['name'],code(requests.delete(f"{BASE}/config/nodes/{GW}/qos/shaper-policies/{s['id']}",headers=H,timeout=60)))
