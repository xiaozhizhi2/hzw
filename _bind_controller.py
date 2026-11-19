import requests, time, json
BASE='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
SN='0S89BZCJ3BYP0'
# find controller
r=requests.get(BASE+'/ensrv/controllers',headers=H,timeout=30); r.raise_for_status()
ctrls=r.json()['rows']
ctrl=next((c for c in ctrls if c['name']=='defaultCtrl'),None)
print('controller:',{k:ctrl.get(k) for k in ('id','name')})
# find dm device
r=requests.get(BASE+'/ensrv/devices',params={'deviceSn':SN,'pageNum':1,'pageSize':20},headers=H,timeout=30); r.raise_for_status()
rows=r.json()['rows']; print('dm rows:',[(x['id'],x['state']) for x in rows])
dev=rows[0]
body=[{'id':dev['id'],'controllers':[{'id':ctrl['id'],'name':ctrl['name'],'priority':1}]}]
r=requests.post(BASE+'/ensrv/devices/controller-binding',json=body,headers=H,timeout=30)
print('bind status:',r.status_code,r.text)
# poll device ztp state
for i in range(20):
    time.sleep(5)
    r=requests.get(BASE+'/ensrv/devices',params={'deviceSn':SN,'pageNum':1,'pageSize':20},headers=H,timeout=30)
    st=r.json()['rows'][0]['state']
    print(i,st)
    if st=='enrolled': break
