# -*- coding: utf-8
import requests, uuid, base64, time
ANCHOR='http://172.17.9.194:3000'
def sh(sn,cmd,timeout=90):
    body={"apiMode":"shell","commandLine":cmd,"commandMode":"sync","needOutput":True,"commissionId":str(uuid.uuid4())}
    r=requests.post(f'{ANCHOR}/enetos/v1/nodes/{sn}/shell/command',json=body,timeout=timeout)
    j=r.json(); return j['data'].get('commandStdout',j) if 'data' in j else j
for sn,base in (('0S89BZCJ3BYP0','eth0'),('0S6N8W23YXJ5N','eth1')):
    lines=['#!/bin/bash','source /opt/vyatta/etc/functions/script-template','configure']
    # 1) delete interface bindings first
    for v in range(3000,3100):
        lines.append(f'delete qos interface {base}.{v}')
    lines.append('commit')
    # 2) then delete shaper definitions
    for v in range(3000,3100):
        lines.append(f'delete qos policy shaper {base}_{v}-Rate-out')
        lines.append(f'delete qos policy shaper {base}_{v}-Rate-in')
    lines += ['commit','save','exit','']
    b64=base64.b64encode('\n'.join(lines).encode()).decode()
    sh(sn,f'echo {b64}|base64 -d > /tmp/qo.sh && nohup bash /tmp/qo.sh > /tmp/qo.out 2>&1 & echo ok')
time.sleep(25)
for sn in ('0S89BZCJ3BYP0','0S6N8W23YXJ5N'):
    print('===',sn); print(sh(sn,'grep -nE "qos|shaper" /config/config.boot || echo NONE; echo OUT; tail -4 /tmp/qo.out'))
