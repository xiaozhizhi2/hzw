import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
ids={'ref':'e72a7a24-9a91-426d-a9fa-c31fb332fa6d','my':'394cd95a-3ab3-46be-8e93-dd136915b53a'}
objs={}
for k,nid in ids.items():
    r=requests.get(f'{MGR}/config/nodes/{nid}/interfaces/ethernets',headers=H,timeout=20)
    objs[k]={x['fullName']:x for x in r.json()['rows']}
keys=sorted(set(objs['ref']['eth1'])|set(objs['my']['eth1']))
for key in keys:
    rv=objs['ref']['eth1'].get(key); mv=objs['my']['eth1'].get(key)
    if rv!=mv: print(key,'\n  ref=',rv,'\n  my =',mv)
