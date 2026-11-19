import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
N='01df4d8e-e4c7-4660-96c8-bd04c07ff963'
d=requests.get(f'{MGR}/nodes/{N}/operations',headers=H,timeout=30).json()
for r in d.get('rows',[]):
    print('==== op',r['operationId'],r['status'],r['description'])
    for t in r.get('taskList',[]):
        print(json.dumps(t,ensure_ascii=False)[:600])
