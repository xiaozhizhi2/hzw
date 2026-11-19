import requests
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
d={}
for nm,node in [('ref','e72a7a24-9a91-426d-a9fa-c31fb332fa6d'),('my','394cd95a-3ab3-46be-8e93-dd136915b53a')]:
    d[nm]=requests.get(f'{MGR}/nodes/{node}',headers=H,timeout=30).json()
for k in ['configParam','groups','maintenance','isManaged','hasZtnaCtrl','SyncOnNextOnline','alertState','onlineState']:
    a,b=d['ref'].get(k),d['my'].get(k)
    if a!=b:
        print('###',k); print(' ref',str(a)[:200]); print(' my ',str(b)[:200])
    else: print('same',k,'=',str(a)[:60])
