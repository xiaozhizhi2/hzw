import requests
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
for nm,node in [('cpe01','3aecda28-5610-4aee-83cf-a0c31215e24d'),('cpegw','394cd95a-3ab3-46be-8e93-dd136915b53a')]:
    d=requests.get(f'{MGR}/config/nodes/{node}/interfaces/ethernets',headers=H,timeout=30).json()
    print('===',nm,'total',d.get('total'))
    for r in d.get('rows',[]):
        ips=[x.get('ipv4') for x in (r.get('ipAddresses') or [])]
        print(' ',r.get('name'),'vlan',r.get('vlan'),ips)
