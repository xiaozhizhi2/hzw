import requests
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
for ip in ['172.17.12.26','172.17.12.25','172.17.12.15']:
    r=requests.get(f'{MGR}/nodes/exploration?pageNum=1&pageSize=100&ipaddress={ip}',headers=H,timeout=20)
    d=r.json(); rows=d.get('rows',[])
    print(ip,'total',d.get('total'),[(x.get('name'),x.get('id'),x.get('organizationId')) for x in rows])
