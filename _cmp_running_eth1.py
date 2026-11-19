import requests
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
for nm,node in [('ref','e72a7a24-9a91-426d-a9fa-c31fb332fa6d'),('my','394cd95a-3ab3-46be-8e93-dd136915b53a')]:
    d=requests.get(f'{MGR}/config/nodes/{node}/running',headers=H,timeout=40).json()
    cmds=d.get('commandList',[])
    eth1=[c for c in cmds if 'eth1' in c and 'vif' not in c]
    print('===',nm,'total',len(cmds),'base eth1:',eth1)
