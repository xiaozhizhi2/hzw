import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
REF='c895db98-90bd-4610-90ce-16aa558be192'
r=requests.get(f'{MGR}/config/nodes/{REF}/routes',headers=H,timeout=20).json()['rows']
for x in r:
    print(json.dumps(x,ensure_ascii=False))
