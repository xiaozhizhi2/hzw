import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
for nm,node in [('ref','e72a7a24-9a91-426d-a9fa-c31fb332fa6d'),('my','394cd95a-3ab3-46be-8e93-dd136915b53a')]:
    d=requests.get(f'{MGR}/nodes/{node}',headers=H,timeout=30).json()
    print('===',nm)
    for itf in d.get('interfaces',[]):
        if itf.get('name')=='eth1' and itf.get('vlan') is None:
            print(json.dumps(itf,ensure_ascii=False,sort_keys=True,indent=1))
