# -*- coding: utf-8
import requests, uuid, base64
ANCHOR='http://172.17.9.194:3000'; SN='0S6N8W23YXJ5N'
def sh(cmd, timeout=120):
    body={"apiMode":"shell","commandLine":cmd,"commandMode":"sync","needOutput":True,
          "commissionId":str(uuid.uuid4())}
    r=requests.post(f'{ANCHOR}/enetos/v1/nodes/{SN}/shell/command',json=body,timeout=timeout)
    j=r.json()
    return j['data'].get('commandStdout', j)

test_shapers=['eth1_3001-Rate-out','eth1_3002-Rate-out','eth1_3003-Rate-out','eth1_3004-Rate-out',
 'eth1_3005-Rate-out','eth1_3006-Rate-out','eth1_3007-Rate-out','eth1_3008-Rate-out',
 'eth1_3009-Rate-out','eth1_3010-Rate-out','eth1_3020-Rate-out','eth1_3050-Rate-out','eth1_3200-Rate-out']
lines=['#!/bin/bash','source /opt/vyatta/etc/functions/script-template','configure']
for q in ['eth1.3001','eth1.3008','eth1.3050']:
    lines.append(f'delete qos interface {q}')
lines.append('delete interfaces ethernet eth1 vif 3001')
for s in test_shapers:
    lines.append(f'delete qos policy shaper {s}')
lines.append('delete protocols static route 10.251.1.0/24')
lines += ['commit','save','exit']
script='\n'.join(lines)
b64=base64.b64encode(script.encode()).decode()
print(sh(f'echo {b64} | base64 -d > /tmp/clean.sh && chmod +x /tmp/clean.sh && echo written'))
print(sh('bash /tmp/clean.sh 2>&1 | tail -40', timeout=180))
