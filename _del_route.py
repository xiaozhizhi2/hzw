# -*- coding: utf-8
import requests, uuid
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
ANCHOR='http://172.17.9.194:3000'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
   "OrganizationId":"*","Content-Type":"application/json"}
node='eccb19cd-9fba-4b2d-a98d-6905ee375a11'
rows=requests.get(f'{MGR}/config/nodes/{node}/routes',headers=H,timeout=20).json()['rows']
for r in rows:
    print('route obj id=',r['id'],'name=',r.get('name'),'type=',r.get('type'))
    dr=requests.delete(f"{MGR}/config/nodes/{node}/routes/{r['id']}",headers=H,timeout=60)
    print('DELETE status=',dr.status_code,dr.text[:200])
# 复核
print('after:',requests.get(f'{MGR}/config/nodes/{node}/routes',headers=H,timeout=20).json())
# 设备侧实际路由表
body={"apiMode":"shell","commandLine":"show ip route static","commandMode":"sync",
      "needOutput":True,"commissionId":str(uuid.uuid4())}
r=requests.post(f'{ANCHOR}/enetos/v1/nodes/0S89BZCJ3BYP0/shell/command',json=body,timeout=60)
j=r.json()
print("--- device show ip route static ---")
print(j['data'].get('commandStdout',j) if 'data' in j else j)
