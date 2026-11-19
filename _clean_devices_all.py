# -*- coding: utf-8
import requests, uuid, base64
ANCHOR='http://172.17.9.194:3000'
def sh(sn,cmd,timeout=60):
    body={"apiMode":"shell","commandLine":cmd,"commandMode":"sync","needOutput":True,
          "commissionId":str(uuid.uuid4())}
    r=requests.post(f'{ANCHOR}/enetos/v1/nodes/{sn}/shell/command',json=body,timeout=timeout)
    j=r.json()
    return j['data'].get('commandStdout',j) if 'data' in j else j
jobs={'0S89BZCJ3BYP0':('eth0','eth0'),
      '0S6N8W23YXJ5N':('eth1','eth1')}
for sn,(base,shpbase) in jobs.items():
    lines=['#!/bin/bash','source /opt/vyatta/etc/functions/script-template','configure']
    for v in (3001,3002,3003):
        lines.append(f'delete qos interface {base}.{v}')
        lines.append(f'delete qos policy shaper {shpbase}_{v}-Rate-out')
        lines.append(f'delete interfaces ethernet {base} vif {v}')
    lines += ['commit','save','exit','']
    script='\n'.join(lines)
    b64=base64.b64encode(script.encode()).decode()
    print(sn, sh(sn,f'echo {b64}|base64 -d > /tmp/c4.sh && nohup bash /tmp/c4.sh > /tmp/c4.out 2>&1 & echo started'))
