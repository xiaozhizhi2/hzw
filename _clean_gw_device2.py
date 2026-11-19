# -*- coding: utf-8
import requests, uuid, base64
ANCHOR='http://172.17.9.194:3000'; SN='0S6N8W23YXJ5N'
def sh(cmd, timeout=120):
    body={"apiMode":"shell","commandLine":cmd,"commandMode":"sync","needOutput":True,
          "commissionId":str(uuid.uuid4())}
    r=requests.post(f'{ANCHOR}/enetos/v1/nodes/{SN}/shell/command',json=body,timeout=timeout)
    j=r.json()
    return j['data'].get('commandStdout', j) if 'data' in j else j
script='''#!/bin/bash
source /opt/vyatta/etc/functions/script-template
configure
delete qos interface eth1.3001
delete qos policy shaper eth1_3001-Rate-out
commit
save
exit
'''
b64=base64.b64encode(script.encode()).decode()
print(sh(f'echo {b64} | base64 -d > /tmp/clean2.sh && chmod +x /tmp/clean2.sh && echo written'))
print(sh('nohup bash /tmp/clean2.sh > /tmp/clean2.out 2>&1 & echo started', timeout=30))
