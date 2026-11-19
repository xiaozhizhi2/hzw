import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
r=requests.get(f'{MGR}/nodes?pageSize=300',headers=H,timeout=30)
rows=r.json()['rows']
want={'e72a7a24-9a91-426d-a9fa-c31fb332fa6d':'ref_cbgw15','394cd95a-3ab3-46be-8e93-dd136915b53a':'my_cpegw'}
for x in rows:
    if x.get('id') in want:
        print('===',want[x['id']])
        print(json.dumps({k:v for k,v in x.items() if k not in ('additionalInfo',)},ensure_ascii=False,indent=0)[:900])
