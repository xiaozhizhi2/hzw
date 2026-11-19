import requests, json, uuid
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
ORG='a7666b85-6622-4635-a228-ac3a227c6b61'
TPL='c31db060-6482-466d-8ffe-b6f61c816225'
body=[{
  'name':'atest-sharedcpe01',
  'organizationId':ORG,
  'osType':'eNetOS',
  'interfaceStandard':{'ethernetCount':1,'wwan0':False,'wwan1':False,'wlm0':False,'usb0':False},
  'templateId':TPL,
}]
r=requests.post(MGR+'/nodes',json=body,headers=H,timeout=60)
print('create',r.status_code,r.text[:500])
if r.status_code in (200,201):
    rid=r.json()
    print('new node id:',rid)
# verify
r=requests.get(MGR+'/nodes',params={'q':'atest-sharedcpe01'},headers=H,timeout=30)
for x in r.json()['rows']:
    print(x['id'],x['name'],x['organizationId'],x['syncState'])
