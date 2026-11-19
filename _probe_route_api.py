# -*- coding: utf-8
import requests, uuid
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
ANCHOR='http://172.17.9.194:3000'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
   "OrganizationId":"*"}
node='eccb19cd-9fba-4b2d-a98d-6905ee375a11'
# 探测 mgr 路由端点
for p in ('routes','static-routes','config/routes','route/static'):
    try:
        r=requests.get(f'{MGR}/config/nodes/{node}/{p}',headers=H,timeout=12)
        print(p,r.status_code,r.text[:120])
    except Exception as e:
        print(p,'err',str(e)[:60])
# 设备侧静态路由
body={"apiMode":"shell","commandLine":"show configuration commands | grep -i static","commandMode":"sync",
      "needOutput":True,"commissionId":str(uuid.uuid4())}
r=requests.post(f'{ANCHOR}/enetos/v1/nodes/0S89BZCJ3BYP0/shell/command',json=body,timeout=60)
j=r.json()
print("--- device static ---")
print(j['data'].get('commandStdout',j) if 'data' in j else j)
