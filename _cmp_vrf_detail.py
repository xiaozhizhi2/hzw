import requests, json
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
for label,N in (('REF','e72a7a24-9a91-426d-a9fa-c31fb332fa6d'),('OLD','394cd95a-3ab3-46be-8e93-dd136915b53a')):
    r=requests.get(f'{MGR}/config/nodes/{N}/vrf',headers=H,timeout=30).json()['rows']
    for x in r:
        print(label,x.get('name'),'tableId=',x.get('tableId'),'cfg=',json.dumps({k:v for k,v in x.items() if k not in ('id','nodeId','organizationId','name','createdBy','createdTime','updatedBy','updatedTime','additionalInfo')},ensure_ascii=False))
