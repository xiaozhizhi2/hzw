import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
REF='c895db98-90bd-4610-90ce-16aa558be192'
NEW='01df4d8e-e4c7-4660-96c8-bd04c07ff963'
ORG='a7666b85-6622-4635-a228-ac3a227c6b61'
r=requests.get(f'{MGR}/config/nodes/{REF}/enet-smartpaths/applications',headers=H,timeout=20)
ref_rows=r.json()['rows']
payload=[]
for a in ref_rows:
    clean={k:a.get(k) for k in ('name','applicationType','dscp','description','ipFamily','destinationList')}
    clean['nodeId']=NEW; clean['organizationId']=ORG
    payload.append(clean)
r=requests.post(f'{MGR}/config/nodes/{NEW}/enet-smartpaths/applications',headers=H,json=payload,timeout=30)
print('create',r.status_code,r.text[:300])
r=requests.get(f'{MGR}/config/nodes/{NEW}/enet-smartpaths/applications',headers=H,timeout=20)
print('apps now:',[(x['name'],x['applicationType']) for x in r.json()['rows']])
