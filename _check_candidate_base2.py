import requests
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
for nm,node in [('ref','e72a7a24-9a91-426d-a9fa-c31fb332fa6d'),('my','394cd95a-3ab3-46be-8e93-dd136915b53a')]:
    d=requests.get(f'{MGR}/config/nodes/{node}/candidate',headers=H,timeout=30).json().get('commandList',[])
    base=[c for c in d if c.strip().startswith('set interfaces ethernet eth1 ') and 'vif' not in c]
    print(nm,base)
