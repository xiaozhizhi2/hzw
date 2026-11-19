import requests
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
N='c895db98-90bd-4610-90ce-16aa558be192'
for kind in ('candidate','running'):
    d=requests.get(f'{MGR}/config/nodes/{N}/{kind}',headers=H,timeout=30).json()
    cl=d.get('commandList') or []
    print('====',kind,'n=',len(cl))
    for c in cl:
        if 'vpn' in c or 'ipsec' in c or 'vlan' in c or 'sub' in c.lower() or 'vlan' in c.lower(): print('  ',c)
