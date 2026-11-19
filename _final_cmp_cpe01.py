import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
REF='c895db98-90bd-4610-90ce-16aa558be192'
NEW='01df4d8e-e4c7-4660-96c8-bd04c07ff963'
def summ(N):
    out={}
    e=requests.get(f'{MGR}/config/nodes/{N}/interfaces/ethernets',headers=H,timeout=20).json()['rows']
    out['eth']=[(x['name'],x['isConfigured'],x['wlType'],[ip.get('ipv4') for ip in x.get('ipAddresses',[])]) for x in e]
    a=requests.get(f'{MGR}/config/nodes/{N}/enet-smartpaths/applications',headers=H,timeout=20).json()['rows']
    out['apps']=[(x['name'],x['applicationType']) for x in a]
    v=requests.get(f'{MGR}/config/nodes/{N}/vrf',headers=H,timeout=20).json()['rows']
    out['vrf']=[x['name'] for x in v]
    r=requests.get(f'{MGR}/config/nodes/{N}/routes',headers=H,timeout=20).json()['rows']
    out['routes']=len(r)
    t=requests.get(f'{MGR}/nodes/{N}/tags',headers=H,timeout=20).json()['rows']
    out['tags']=[(x['key'],x['value']) for x in t]
    return out
print("REF:",json.dumps(summ(REF),ensure_ascii=False))
print("NEW:",json.dumps(summ(NEW),ensure_ascii=False))
