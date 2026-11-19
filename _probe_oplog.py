import requests
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
GW='394cd95a-3ab3-46be-8e93-dd136915b53a'
r=requests.get(f'{MGR}/nodes/{GW}/operations/logs?pageNum=1&pageSize=20',headers=H,timeout=20)
print(r.status_code)
import json
d=r.json()
for x in d.get('rows',[])[:20]:
    print(x.get('createdTime'),x.get('operationName'),x.get('status'),str(x.get('result'))[:120])
