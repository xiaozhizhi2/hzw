# -*- coding: utf-8
import requests, uuid, base64, time
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
ANCHOR='http://172.17.9.194:3000'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
   "OrganizationId":"*","Content-Type":"application/json"}
NODES={'eccb19cd-9fba-4b2d-a98d-6905ee375a11':('0S89BZCJ3BYP0','eth0',set()),
       '394cd95a-3ab3-46be-8e93-dd136915b53a':('0S6N8W23YXJ5N','eth1',
            {'eth1_7','eth1_14','eth1_188','eth1_2102'})}
def anchor_sh(sn,cmd,timeout=90):
    body={"apiMode":"shell","commandLine":cmd,"commandMode":"sync","needOutput":True,
          "commissionId":str(uuid.uuid4())}
    r=requests.post(f'{ANCHOR}/enetos/v1/nodes/{sn}/shell/command',json=body,timeout=timeout)
    j=r.json()
    return j['data'].get('commandStdout',j) if 'data' in j else j
for node,(sn,base,keep) in NODES.items():
    print('====',sn)
    # 删 Route 对象（全部，含空对象）
    for r in requests.get(f'{MGR}/config/nodes/{node}/routes',headers=H,timeout=20).json()['rows']:
        print(' route del',r['id'],requests.delete(f'{MGR}/config/nodes/{node}/routes/{r["id"]}',headers=H,timeout=60).status_code)
    # 删 binding + 非基线 shaper
    for b in requests.get(f'{MGR}/config/nodes/{node}/qos/shaper-policies/bindings',headers=H,timeout=20).json()['rows']:
        requests.delete(f'{MGR}/config/nodes/{node}/qos/shaper-policies/bindings/{b["id"]}',headers=H,timeout=60)
    for s in requests.get(f'{MGR}/config/nodes/{node}/qos/shaper-policies',headers=H,timeout=20).json()['rows']:
        if not any(s['name'].startswith(k) for k in keep):
            print(' shaper del',s['name'],requests.delete(f'{MGR}/config/nodes/{node}/qos/shaper-policies/{s["id"]}',headers=H,timeout=60).status_code)
    # 设备侧：删残留 qos interface 引用（3001-3019）
    lines=['#!/bin/bash','source /opt/vyatta/etc/functions/script-template','configure']
    for v in range(3001,3020):
        lines.append(f'delete qos interface {base}.{v}')
    lines += ['commit','save','exit','']
    b64=base64.b64encode('\n'.join(lines).encode()).decode()
    anchor_sh(sn,f'echo {b64}|base64 -d > /tmp/p.sh && nohup bash /tmp/p.sh > /tmp/p.out 2>&1 & echo started')
print('wait device...'); time.sleep(25)
for node,(sn,base,keep) in NODES.items():
    print(sn, anchor_sh(sn,'cat /tmp/p.out'))
