# -*- coding: utf-8
import requests, uuid, base64, time
ANCHOR='http://172.17.9.194:3000'
def sh(sn,cmd,timeout=90):
    body={"apiMode":"shell","commandLine":cmd,"commandMode":"sync","needOutput":True,
          "commissionId":str(uuid.uuid4())}
    r=requests.post(f'{ANCHOR}/enetos/v1/nodes/{sn}/shell/command',json=body,timeout=timeout)
    j=r.json()
    return j['data'].get('commandStdout',j) if 'data' in j else j
jobs={
 '0S89BZCJ3BYP0':['#!/bin/bash','source /opt/vyatta/etc/functions/script-template','configure',
    'delete qos interface eth0.3008','delete qos policy shaper eth0_3008-Rate-out',
    'delete interfaces ethernet eth0 vif 3008','commit','save','exit',''],
 '0S6N8W23YXJ5N':['#!/bin/bash','source /opt/vyatta/etc/functions/script-template','configure',
    'delete qos interface eth1.3008','delete qos policy shaper eth1_3004-Rate-out',
    'delete qos policy shaper eth1_3008-Rate-out','delete protocols static route 10.251.10.0/24',
    'delete interfaces ethernet eth1 vif 3004','delete interfaces ethernet eth1 vif 3008',
    'commit','save','exit',''],
}
for sn,lines in jobs.items():
    b64=base64.b64encode('\n'.join(lines).encode()).decode()
    print(sn, sh(sn,f'echo {b64}|base64 -d > /tmp/dr.sh && nohup bash /tmp/dr.sh > /tmp/dr.out 2>&1 & echo started'))
time.sleep(28)
for sn in jobs:
    print('=====',sn); print(sh(sn,'cat /tmp/dr.out'))
