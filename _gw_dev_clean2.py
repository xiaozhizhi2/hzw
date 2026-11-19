# -*- coding: utf-8
import requests, uuid, base64, time
ANCHOR='http://172.17.9.194:3000'
def sh(sn,cmd,timeout=90):
    body={"apiMode":"shell","commandLine":cmd,"commandMode":"sync","needOutput":True,"commissionId":str(uuid.uuid4())}
    r=requests.post(f'{ANCHOR}/enetos/v1/nodes/{sn}/shell/command',json=body,timeout=timeout)
    j=r.json(); return j['data'].get('commandStdout',j) if 'data' in j else j
sn='0S6N8W23YXJ5N'
lines=['#!/bin/bash','source /opt/vyatta/etc/functions/script-template','configure']
lines.append('delete qos interface eth1.3008')
for name in ('eth1_3004-Rate-out','eth1_3008-Rate-out'):
    lines.append(f'delete qos policy shaper {name}')
lines += ['commit','save','exit','']
b64=base64.b64encode('\n'.join(lines).encode()).decode()
print(sh(sn,f'echo {b64}|base64 -d > /tmp/gc2.sh && nohup bash /tmp/gc2.sh > /tmp/gc2.out 2>&1 & echo started'))
time.sleep(18)
print(sh(sn,'cat /tmp/gc2.out'))
print('test qos now:',sh(sn,"grep -E '3004|3008' /config/config.boot || echo NONE"))
