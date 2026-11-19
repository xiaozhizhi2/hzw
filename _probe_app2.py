import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
ref='c895db98-90bd-4610-90ce-16aa558be192'
r=requests.get(f'{MGR}/config/nodes/{ref}/enet-smartpaths/applications',headers=H,timeout=20)
d=r.json()
rows=d['rows'] if 'rows' in d else d
print(json.dumps(rows,ensure_ascii=False,indent=1))
