import requests
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
GW='394cd95a-3ab3-46be-8e93-dd136915b53a'
for q in ['','name=eth1','vlan=0','fullName=eth1','isConfigured=true','wlType=null']:
    r=requests.get(f'{MGR}/config/nodes/{GW}/interfaces/ethernets',headers=H,params=q,timeout=30)
    try: d=r.json(); print(q or '(none)','-> total',d.get('total'),[x.get('fullName') for x in d.get('rows',[])])
    except: print(q,r.status_code,r.text[:80])
