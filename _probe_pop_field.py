import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
for name,nid in [('ref_cbgw15','e72a7a24-9a91-426d-a9fa-c31fb332fa6d'),('my_cpegw','394cd95a-3ab3-46be-8e93-dd136915b53a')]:
    r=requests.get(f'{MGR}/nodes/{nid}',headers=H,timeout=20)
    d=r.json()
    print(name,'pop=',d.get('pop'),'circuitId=',d.get('circuitId'),'site=',(d.get('site') or {}).get('name'))
