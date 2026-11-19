import requests
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
basearn='[{"region":"*","accountId":"*","isName":true,"resource":"*"}]'
for org in ['*','695d02da-e695-469d-b193-ad71e281484c','a7666b85-6622-4635-a228-ac3a227c6b61']:
    H={'Permissionarn':basearn,'OrganizationId':org}
    r=requests.get(f'{MGR}/nodes/exploration',headers=H,params={'ipaddress':'172.17.12.26','pageNum':1,'pageSize':10},timeout=20)
    d=r.json(); print('org',org,'total',d.get('total'),[x.get('name') for x in d.get('rows',[])])
