import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
REF='c895db98-90bd-4610-90ce-16aa558be192'
r=requests.get(f'{MGR}/config/nodes/{REF}/interfaces/ethernets',headers=H,timeout=20)
for e in r.json()['rows']:
    print(e.get('name'),'rate=',json.dumps(e.get('rate')))
