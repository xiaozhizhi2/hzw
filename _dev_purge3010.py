# -*- coding: utf-8
import requests, uuid, base64, time
ANCHOR='http://172.17.9.194:3000'
def sh(sn,cmd,timeout=90):
    body={"apiMode":"shell","commandLine":cmd,"commandMode":"sync","needOutput":True,"commissionId":str(uuid.uuid4())}
    r=requests.post(f'{ANCHOR}/enetos/v1/nodes/{sn}/shell/command',json=body,timeout=timeout)
    j=r.json(); return j['data'].get('commandStdout',j) if 'data' in j else j
jobs=[('0S89BZCJ3BYP0','eth0'),('0S6N8W23YXJ5N','eth1')]
for sn,base in jobs:
    lines=['#!/bin/bash','source /opt/vyatta/etc/functions/script-template','configure',
           f'delete qos interface {base}.3010',f'delete qos policy shaper {base}_3010-Rate-out',
           'commit','save','exit','']
    b64=base64.b64encode('\n'.join(lines).encode()).decode()
    sh(sn,f'echo {b64}|base64 -d > /tmp/p3010.sh && nohup bash /tmp/p3010.sh > /tmp/p3010.out 2>&1 & echo ok')
time.sleep(18)
for sn,base in jobs: print(sn,sh(sn,"grep 3010 /config/config.boot || echo NONE"))
