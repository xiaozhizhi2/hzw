# -*- coding: utf-8
import requests, uuid, base64, time
ANCHOR='http://172.17.9.194:3000'
def sh(sn,cmd,timeout=90):
    body={"apiMode":"shell","commandLine":cmd,"commandMode":"sync","needOutput":True,"commissionId":str(uuid.uuid4())}
    r=requests.post(f'{ANCHOR}/enetos/v1/nodes/{sn}/shell/command',json=body,timeout=timeout)
    j=r.json(); return j['data'].get('commandStdout',j) if 'data' in j else j
sn='0S6N8W23YXJ5N'
lines=['#!/bin/bash','source /opt/vyatta/etc/functions/script-template','configure',
 'delete interfaces ethernet eth1 vif 3004','commit','save','exit','']
b64=base64.b64encode('\n'.join(lines).encode()).decode()
sh(sn,f'echo {b64}|base64 -d > /tmp/d4.sh && nohup bash /tmp/d4.sh > /tmp/d4.out 2>&1 & echo ok')
time.sleep(18)
print(sh(sn,"grep -nE 'vif 3004|10.250.4' /config/config.boot || echo NONE; tail -2 /tmp/d4.out"))
