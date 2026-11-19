import requests
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
GW='394cd95a-3ab3-46be-8e93-dd136915b53a'
d=requests.delete(f'{MGR}/config/nodes/{GW}/interfaces/ethernets/337ae112-1784-4814-8c6d-a5e599edb009',headers=H,timeout=30)
print('delete',d.status_code,d.text[:200])
