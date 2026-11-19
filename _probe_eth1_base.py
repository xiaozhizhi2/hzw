import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
for name,nid in [('ref_cbgw15','e72a7a24-9a91-426d-a9fa-c31fb332fa6d'),('my_cpegw','394cd95a-3ab3-46be-8e93-dd136915b53a')]:
    r=requests.get(f'{MGR}/config/nodes/{nid}/interfaces/ethernets',headers=H,timeout=20)
    for x in r.json()['rows']:
        if x['fullName'] in ('eth1',):
            print('===',name)
            print(json.dumps({k:v for k,v in x.items() if k not in ('id',)},ensure_ascii=False)[:700])
