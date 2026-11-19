import requests, json
M='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
node='01df4d8e-e4c7-4660-96c8-bd04c07ff963'
r=requests.get(f'{M}/nodes/{node}',headers=H,timeout=30)
print(r.status_code)
n=r.json(); print({k:n.get(k) for k in ('syncState','onlineState','bindState')})
