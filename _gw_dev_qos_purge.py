# -*- coding: utf-8
import requests, uuid, base64, time
ANCHOR='http://172.17.9.194:3000'
def sh(sn,cmd,timeout=90):
    body={"apiMode":"shell","commandLine":cmd,"commandMode":"sync","needOutput":True,"commissionId":str(uuid.uuid4())}
    r=requests.post(f'{ANCHOR}/enetos/v1/nodes/{sn}/shell/command',json=body,timeout=timeout)
    j=r.json(); return j['data'].get('commandStdout',j) if 'data' in j else j
sn='0S6N8W23YXJ5N'
lines=['#!/bin/bash','source /opt/vyatta/etc/functions/script-template','configure']
for i in ('3801','3802'):
    lines.append(f'delete qos interface eth1.{i}')
for name in ('eth1_3001-Rate-out','eth1_3077-Rate-out','eth1_3801-Rate-out','eth1_3802-Rate-out'):
    lines.append(f'delete qos policy shaper {name}')
lines += ['commit','save','exit','']
b64=base64.b64encode('\n'.join(lines).encode()).decode()
print(sh(sn,f'echo {b64}|base64 -d > /tmp/gp.sh && nohup bash /tmp/gp.sh > /tmp/gp.out 2>&1 & echo started'))
time.sleep(20)
print(sh(sn,'cat /tmp/gp.out'))
print('verify interfaces:',sh(sn,"grep -n 'interface eth' /config/config.boot | grep 38 || echo NONE"))
print('verify test shapers:',sh(sn,"grep -E 'shaper eth1_(3001|3077|3801|3802)' /config/config.boot || echo NONE"))
