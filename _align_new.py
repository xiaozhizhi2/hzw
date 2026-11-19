import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
REF='c895db98-90bd-4610-90ce-16aa558be192'
NEW='eccb19cd-9fba-4b2d-a98d-6905ee375a11'
ORG='a7666b85-6622-4635-a228-ac3a227c6b61'
# 1. clone applications
r=requests.get(f'{MGR}/config/nodes/{REF}/enet-smartpaths/applications',headers=H,timeout=20)
payload=[]
for a in r.json()['rows']:
    clean={k:a.get(k) for k in ('name','applicationType','dscp','description','ipFamily','destinationList')}
    clean['nodeId']=NEW; clean['organizationId']=ORG; payload.append(clean)
r=requests.post(f'{MGR}/config/nodes/{NEW}/enet-smartpaths/applications',headers=H,json=payload,timeout=30)
print('apps create:',r.status_code,r.text[:200])
r=requests.get(f'{MGR}/config/nodes/{NEW}/enet-smartpaths/applications',headers=H,timeout=20)
print('apps now:',[(x['name'],x['applicationType']) for x in r.json()['rows']])
# 2. tag
body=[{'nodeId':NEW,'tags':[{'nodeId':NEW,'organizationId':ORG,'key':'sxt_nni_ip','value':'172.168.213.11','description':'商信通测试ip'}]}]
r=requests.post(MGR+'/nodes/tags',headers=H,json=body,timeout=30)
print('tag:',r.status_code,r.text[:150])
r=requests.get(f'{MGR}/nodes/{NEW}/tags',headers=H,timeout=20)
print('tags now:',[(x['key'],x['value']) for x in r.json()['rows']])
# 3. eth0 config
r=requests.get(f'{MGR}/config/nodes/{NEW}/interfaces/ethernets',headers=H,timeout=20)
eth0=[e for e in r.json()['rows'] if e.get('name')=='eth0'][0]; eid=eth0['id']
itf={'id':eid,'nodeId':NEW,'organizationId':ORG,'name':'eth0','bizType':'InterfaceEthernet','isConfigured':True,
     'wlType':'WAN','ipFamily':'IPv4','vrf':{'name':'default'},'rate':{'in':0,'out':0,'direction':None},
     'ipAddresses':[{'ipFamily':'IPv4','ipv4':'172.17.12.25/24'}]}
r=requests.put(f'{MGR}/config/nodes/{NEW}/interfaces/ethernets/{eid}',headers=H,json=itf,timeout=30)
print('eth0 put:',r.status_code,r.text[:200])
r=requests.get(f'{MGR}/config/nodes/{NEW}/interfaces/ethernets',headers=H,timeout=20)
for e in r.json()['rows']:
    print(e.get('name'),e.get('isConfigured'),[ip.get('ipv4') for ip in e.get('ipAddresses',[])])
