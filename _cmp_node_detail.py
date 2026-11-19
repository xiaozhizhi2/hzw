import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
d={}
for nm,node in [('ref','e72a7a24-9a91-426d-a9fa-c31fb332fa6d'),('my','394cd95a-3ab3-46be-8e93-dd136915b53a')]:
    r=requests.get(f'{MGR}/nodes/{node}',headers=H,timeout=30)
    d[nm]=r.json()
keys=set(d['ref'])|set(d['my'])
for k in sorted(keys):
    a,b=d['ref'].get(k),d['my'].get(k)
    if a!=b and k not in ('id','name','organizationId','createdBy','createdTime','updatedBy','updatedTime','additionalInfo','site','location','circuitId','description'):
        print('###',k); print(' ref',str(a)[:150]); print(' my ',str(b)[:150])
