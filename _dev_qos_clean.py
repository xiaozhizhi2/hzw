# -*- coding: utf-8
import requests, uuid, base64, time
MGR='http://172.17.9.192:9205/enetxus/mgr/v2'
ANCHOR='http://172.17.9.194:3000'
H={"Permissionarn":'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',"OrganizationId":"*","Content-Type":"application/json"}
def sh(sn,cmd,timeout=60):
    body={"apiMode":"shell","commandLine":cmd,"commandMode":"sync","needOutput":True,"commissionId":str(uuid.uuid4())}
    r=requests.post(f'{ANCHOR}/enetos/v1/nodes/{sn}/shell/command',json=body,timeout=timeout)
    j=r.json(); return j['data'].get('commandStdout',j) if 'data' in j else j
for sn,base in (('0S89BZCJ3BYP0','eth0'),('0S6N8W23YXJ5N','eth1')):
    lines=['#!/bin/bash','source /opt/vyatta/etc/functions/script-template','configure']
    for v in range(3000,3100):
        lines.append(f'delete qos interface {base}.{v}')
    lines += ['commit','save','exit','']
    b64=base64.b64encode('\n'.join(lines).encode()).decode()
    sh(sn,f'echo {b64}|base64 -d > /tmp/qc.sh && nohup bash /tmp/qc.sh > /tmp/qc.out 2>&1 & echo started')
time.sleep(20)
for sn in ('0S89BZCJ3BYP0','0S6N8W23YXJ5N'):
    print(sn,sh(sn,'cat /tmp/qc.out; grep -n "interface eth" /config/config.boot | grep 30 || echo QOS_CLEAN'))
# 同步 cpe01
node='eccb19cd-9fba-4b2d-a98d-6905ee375a11'
requests.post(f'{MGR}/config/nodes/{node}/synchronization',headers=H,json={"additionalInfo":None},timeout=60)
end=time.time()+240
while time.time()<end:
    s=requests.get(f'{MGR}/nodes/{node}',headers=H,timeout=20).json().get('syncState')
    if s=='Synchronized': print('cpe01 synced'); break
    time.sleep(6)
