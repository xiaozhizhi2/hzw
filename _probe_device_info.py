import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
d={}
for nm,node in [('ref','e72a7a24-9a91-426d-a9fa-c31fb332fa6d'),('my','394cd95a-3ab3-46be-8e93-dd136915b53a')]:
    d[nm]=requests.get(f'{MGR}/nodes/{node}',headers=H,timeout=30).json().get('deviceInfo')
print('REF',json.dumps(d['ref'],ensure_ascii=False,indent=1)[:800])
print('MY',json.dumps(d['my'],ensure_ascii=False,indent=1)[:800])
