import requests
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
d={}
for nm,node in [('ref','e72a7a24-9a91-426d-a9fa-c31fb332fa6d'),('my','394cd95a-3ab3-46be-8e93-dd136915b53a')]:
    d[nm]=requests.get(f'{MGR}/config/nodes/{node}/candidate',headers=H,timeout=30).json().get('commandList',[])
    print(nm,'total cmds',len(d[nm]))
# show eth1 base related lines
for nm in d:
    print('===',nm)
    for c in d[nm]:
        if 'eth1' in c and not any(x in c for x in ['.7','.14','.188','.13','.2102','.300','.320','.345']):
            print(' ',c[:110])
