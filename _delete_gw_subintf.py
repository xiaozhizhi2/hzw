import requests
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
NODE='394cd95a-3ab3-46be-8e93-dd136915b53a'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
d=requests.get(f'{MGR}/config/nodes/{NODE}/interfaces/ethernets',headers=H,timeout=30).json()
targets=[r for r in d['rows'] if r.get('vlan') is not None]
for r in targets:
    iid=r['id']; full=r.get('fullName')
    resp=requests.delete(f'{MGR}/config/nodes/{NODE}/interfaces/ethernets/{iid}',headers=H,timeout=60)
    print('delete',full,iid,resp.status_code)
after=requests.get(f'{MGR}/config/nodes/{NODE}/interfaces/ethernets',headers=H,timeout=30).json()
print('--- after total',after['total'])
for r in after['rows']: print(' ',r.get('fullName'),'vlan',r.get('vlan'))
