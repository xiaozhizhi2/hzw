import requests
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
NEW='01df4d8e-e4c7-4660-96c8-bd04c07ff963'
ORG='a7666b85-6622-4635-a228-ac3a227c6b61'
r=requests.get(f'{MGR}/config/nodes/{NEW}/interfaces/ethernets',headers=H,timeout=20)
eth0=[e for e in r.json()['rows'] if e.get('name')=='eth0'][0]
eid=eth0['id']
body={
 'id':eid,'nodeId':NEW,'organizationId':ORG,
 'name':'eth0','bizType':'InterfaceEthernet','isConfigured':True,'wlType':'WAN','ipFamily':'IPv4',
 'vrf':{'name':'default'},
 'rate':{'in':0,'out':0,'direction':None},
 'ipAddresses':[{'ipFamily':'IPv4','ipv4':'172.17.12.25/24'}],
}
r=requests.put(f'{MGR}/config/nodes/{NEW}/interfaces/ethernets/{eid}',headers=H,json=body,timeout=30)
print(r.status_code,r.text[:300])
r=requests.get(f'{MGR}/config/nodes/{NEW}/interfaces/ethernets',headers=H,timeout=20)
for e in r.json()['rows']:
    print(e.get('name'),e.get('isConfigured'),[ip.get('ipv4') for ip in e.get('ipAddresses',[])])
