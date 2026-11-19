import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
N='01df4d8e-e4c7-4660-96c8-bd04c07ff963'
d=requests.get(f'{MGR}/nodes/{N}/operations',headers=H,timeout=30).json()
for r in d.get('rows',[]):
    for t in r.get('taskList',[]):
        if t['taskName']=='SyncConf':
            p=json.loads(t['param'])
            print('op',r['operationId'],'status',t['status'],'commissionId',t.get('commissionId'))
            print(json.dumps(p,ensure_ascii=False,indent=1)[:2500])
