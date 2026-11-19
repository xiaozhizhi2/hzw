import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
d=requests.get(f'{MGR}/nodes/01df4d8e-e4c7-4660-96c8-bd04c07ff963',headers=H,timeout=60).json()
def walk(o,p=''):
    if isinstance(o,dict):
        for k,v in o.items():
            if isinstance(v,(dict,list)): walk(v,p+k+'.')
            else: print(p+k,'=',v)
    elif isinstance(o,list):
        print(p,'[list len',len(o),']')
walk(d)
