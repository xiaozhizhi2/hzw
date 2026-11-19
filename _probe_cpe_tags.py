import requests
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
for nm,node in [('cpe01','3aecda28-5610-4aee-83cf-a0c31215e24d'),('refCPE','c895db98-90bd-4610-90ce-16aa558be192')]:
    d=requests.get(f'{MGR}/nodes/{node}',headers=H,timeout=30).json()
    print(nm, d.get('tags'))
