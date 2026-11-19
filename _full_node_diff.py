import requests, json, re
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
d={}
for nm,node in [('ref','e72a7a24-9a91-426d-a9fa-c31fb332fa6d'),('my','394cd95a-3ab3-46be-8e93-dd136915b53a')]:
    d[nm]=requests.get(f'{MGR}/nodes/{node}',headers=H,timeout=30).json()
# compare top-level scalar fields (exclude nested lists handled separately)
for k in sorted(set(d['ref'])|set(d['my'])):
    v=d['ref'].get(k)
    if isinstance(v,(list,dict)): continue
    if d['ref'].get(k)!=d['my'].get(k):
        print('###',k); print(' ref',str(d['ref'].get(k))[:100]); print(' my ',str(d['my'].get(k))[:100])
