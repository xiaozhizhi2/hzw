import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
N='01df4d8e-e4c7-4660-96c8-bd04c07ff963'
for kind in ('candidate','running'):
    d=requests.get(f'{MGR}/config/nodes/{N}/{kind}',headers=H,timeout=30).json()
    cl=d.get('commandList') or []
    print('====',kind,'commands=',len(cl))
    for c in cl: print('  ',c if isinstance(c,str) else json.dumps(c,ensure_ascii=False)[:160])
