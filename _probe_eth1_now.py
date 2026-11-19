import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
for nm,node in [('ref','e72a7a24-9a91-426d-a9fa-c31fb332fa6d'),('my','394cd95a-3ab3-46be-8e93-dd136915b53a')]:
    r=requests.get(f'{MGR}/config/nodes/{node}/interfaces/ethernets',headers=H,timeout=30)
    print('===',nm)
    for it in r.json()['rows']:
        if it.get('name')=='eth1':
            print(json.dumps(it,ensure_ascii=False,indent=1))
