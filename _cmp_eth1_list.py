import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
d={}
for nm,node in [('ref','e72a7a24-9a91-426d-a9fa-c31fb332fa6d'),('my','394cd95a-3ab3-46be-8e93-dd136915b53a')]:
    rows=requests.get(f'{MGR}/config/nodes/{node}/interfaces/ethernets',headers=H,timeout=30).json()['rows']
    d[nm]=[x for x in rows if x.get('fullName')=='eth1'][0]
print('REF',json.dumps(d['ref'],ensure_ascii=False,indent=1))
print('MY',json.dumps(d['my'],ensure_ascii=False,indent=1))
