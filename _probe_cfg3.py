import requests
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
checks=[('cpe01','3aecda28-5610-4aee-83cf-a0c31215e24d','eth0'),
        ('cpegw','394cd95a-3ab3-46be-8e93-dd136915b53a','eth1'),
        ('cpegw','394cd95a-3ab3-46be-8e93-dd136915b53a','eth0')]
for nm,nid,port in checks:
    r=requests.get(f'{MGR}/config/nodes/{nid}/interfaces/ethernets',headers=H,timeout=20)
    x=next(i for i in r.json()['rows'] if i['fullName']==port)
    print(nm,port,'isConfigured=',x['isConfigured'],'wlType=',x['wlType'])
