import requests, json
M='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'internal','OrganizationId':'a7666b85-6622-4635-a228-ac3a227c6b61'}
node='01df4d8e-e4c7-4660-96c8-bd04c07ff963'
r=requests.get(f'{M}/nodes/{node}',headers=H,timeout=30)
n=r.json()
for k in ('syncState','onlineState','bindState'): print(k,n.get(k))
