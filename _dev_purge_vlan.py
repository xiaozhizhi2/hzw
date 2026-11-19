# -*- coding: utf-8
import sys, requests, uuid, base64, time
ANCHOR='http://172.17.9.194:3000'
vlans=[int(x) for x in sys.argv[1:]] or [3023]
def sh(sn,cmd,timeout=90):
    body={"apiMode":"shell","commandLine":cmd,"commandMode":"sync","needOutput":True,"commissionId":str(uuid.uuid4())}
    r=requests.post(f'{ANCHOR}/enetos/v1/nodes/{sn}/shell/command',json=body,timeout=timeout)
    j=r.json(); return j['data'].get('commandStdout',j) if 'data' in j else j
for sn,base in (('0S89BZCJ3BYP0','eth0'),('0S6N8W23YXJ5N','eth1')):
    lines=['#!/bin/bash','source /opt/vyatta/etc/functions/script-template','configure']
    for v in vlans:
        lines.append(f'delete interfaces ethernet {base} vif {v}')
        lines.append(f'delete qos interface {base}.{v}')
        lines.append(f'delete qos policy shaper {base}_{v}-Rate-out')
        lines.append(f'delete qos policy shaper {base}_{v}-Rate-in')
        lines.append(f'delete protocols static route 10.251.{v-3000}.0/24')
    lines += ['commit','save','exit','']
    b64=base64.b64encode('\n'.join(lines).encode()).decode()
    sh(sn,f'echo {b64}|base64 -d > /tmp/pv.sh && nohup bash /tmp/pv.sh > /tmp/pv.out 2>&1 & echo ok')
time.sleep(20)
for sn in ('0S89BZCJ3BYP0','0S6N8W23YXJ5N'):
    print(sn,sh(sn,"grep -nE '30[0-9][0-9]|10.251' /config/config.boot || echo NONE"))
