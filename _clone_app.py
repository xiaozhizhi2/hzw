import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
REF='c895db98-90bd-4610-90ce-16aa558be192'
CPE01='3aecda28-5610-4aee-83cf-a0c31215e24d'
ORG='695d02da-e695-469d-b193-ad71e281484c'
r=requests.get(f'{MGR}/config/nodes/{REF}/enet-smartpaths/applications',headers=H,timeout=20)
ref_rows=r.json()['rows']
payload=[]
for a in ref_rows:
    clean={k:a.get(k) for k in ('name','applicationType','dscp','description','ipFamily','destinationList')}
    clean['nodeId']=CPE01; clean['organizationId']=ORG
    payload.append(clean)
r=requests.post(f'{MGR}/config/nodes/{CPE01}/enet-smartpaths/applications',headers=H,json=payload,timeout=30)
print('create',r.status_code,r.text[:200])
r=requests.get(f'{MGR}/config/nodes/{CPE01}/enet-smartpaths/applications',headers=H,timeout=20)
print('cpe01 apps now:',[(x['name'],x['applicationType']) for x in r.json()['rows']])
