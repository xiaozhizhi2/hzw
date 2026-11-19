import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
REF='e72a7a24-9a91-426d-a9fa-c31fb332fa6d'
def g(p):
    r=requests.get(f'{MGR}/config/nodes/{REF}/{p}',headers=H,timeout=30)
    return r.status_code,(r.json() if r.headers.get('content-type','').startswith('application/json') else r.text)
for p in ('interfaces/ethernets','vrf','routes','enet-smartpaths/applications'):
    c,d=g(p)
    if isinstance(d,dict) and 'rows' in d:
        print(p,[(x.get('name'),x.get('wlType'),x.get('isConfigured')) for x in d['rows']])
    else:
        print(p,c,str(d)[:100])
r=requests.get(f'{MGR}/nodes/{REF}/tags',headers=H,timeout=20)
print('tags:',[(x['key'],x['value']) for x in r.json().get('rows',[])])
