import requests
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
NEW='01df4d8e-e4c7-4660-96c8-bd04c07ff963'
ORG='a7666b85-6622-4635-a228-ac3a227c6b61'
body=[{'nodeId':NEW,'tags':[{'nodeId':NEW,'organizationId':ORG,
    'key':'sxt_nni_ip','value':'172.168.213.11','description':'商信通测试ip'}]}]
r=requests.post(MGR+'/nodes/tags',headers=H,json=body,timeout=30)
print(r.status_code,r.text[:200])
r=requests.get(f'{MGR}/nodes/{NEW}/tags',headers=H,timeout=20)
print('tags now:',[(x['key'],x['value']) for x in r.json()['rows']])
