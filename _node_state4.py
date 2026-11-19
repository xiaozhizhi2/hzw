import requests, json, time
M='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'internal','OrganizationId':'a7666b85-6622-4635-a228-ac3a227c6b61'}
node='01df4d8e-e4c7-4660-96c8-bd04c07ff963'
for i in range(3):
    r=requests.get(f'{M}/nodes/{node}',headers=H,timeout=30)
    print(i,r.status_code,r.text[:120])
    if r.status_code==200:
        n=r.json(); print({k:n.get(k) for k in ('syncState','onlineState','bindState')}); break
    time.sleep(3)
