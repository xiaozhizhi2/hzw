import requests
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
N='01df4d8e-e4c7-4660-96c8-bd04c07ff963'
r=requests.get(f'{MGR}/config/nodes/{N}/interfaces/ethernets',headers=H,timeout=20)
for e in r.json()['rows']:
    print(e.get('name'),e.get('isConfigured'),e.get('wlType'),[ip.get('ipv4') for ip in e.get('ipAddresses',[])])
