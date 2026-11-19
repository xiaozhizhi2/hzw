import requests
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
REF='c895db98-90bd-4610-90ce-16aa558be192'
NEW='01df4d8e-e4c7-4660-96c8-bd04c07ff963'
def eths(N):
    r=requests.get(f'{MGR}/config/nodes/{N}/interfaces/ethernets',headers=H,timeout=20)
    return r.json()['rows']
for label,N in (('REF',REF),('NEW',NEW)):
    for e in eths(N):
        ips=[ip.get('ipv4') for ip in e.get('ipAddresses',[])]
        print(label,e.get('name'),'wlType=',e.get('wlType'),'isConfigured=',e.get('isConfigured'),'ips=',ips,'vrf=',(e.get('vrf') or {}).get('name'))
