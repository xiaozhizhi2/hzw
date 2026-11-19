import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*','Content-Type':'application/json'}
GW='394cd95a-3ab3-46be-8e93-dd136915b53a'
tags=requests.get(f'{MGR}/nodes/{GW}/tags',headers=H,timeout=20).json()['rows']
body=[{"nodeId":GW,"tags":tags}]
r=requests.delete(f'{MGR}/nodes/tags',headers=H,json=body,timeout=20)
print('delete',r.status_code,r.text[:200])
print('remaining',requests.get(f'{MGR}/nodes/{GW}/tags',headers=H,timeout=20).json()['rows'])
