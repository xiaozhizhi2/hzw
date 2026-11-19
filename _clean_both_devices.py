# -*- coding: utf-8
import requests, uuid, base64
ANCHOR='http://172.17.9.194:3000'
def sh(sn,cmd,timeout=60):
    body={"apiMode":"shell","commandLine":cmd,"commandMode":"sync","needOutput":True,
          "commissionId":str(uuid.uuid4())}
    r=requests.post(f'{ANCHOR}/enetos/v1/nodes/{sn}/shell/command',json=body,timeout=timeout)
    j=r.json()
    return j['data'].get('commandStdout',j) if 'data' in j else j
jobs={'0S89BZCJ3BYP0':('eth0.3001','eth0_3001-Rate-out'),
      '0S6N8W23YXJ5N':('eth1.3001','eth1_3001-Rate-out')}
for sn,(qif,shp) in jobs.items():
    script=f'''#!/bin/bash
source /opt/vyatta/etc/functions/script-template
configure
delete qos interface {qif}
delete qos policy shaper {shp}
commit
save
exit
'''
    b64=base64.b64encode(script.encode()).decode()
    print(sn, sh(sn,f'echo {b64}|base64 -d > /tmp/c3.sh && nohup bash /tmp/c3.sh > /tmp/c3.out 2>&1 & echo started'))
