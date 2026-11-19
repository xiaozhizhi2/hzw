import requests, json
M='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'internal','OrganizationId':'a7666b85-6622-4635-a228-ac3a227c6b61'}
r=requests.get(f'{M}/nodes',headers=H,params={'page':1,'perPage':5},timeout=30)
print(r.status_code, r.text[:400])
