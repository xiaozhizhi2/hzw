# -*- coding: utf-8
import requests, uuid
ANCHOR='http://172.17.9.194:3000'
def sh(sn,cmd,timeout=60):
    body={"apiMode":"shell","commandLine":cmd,"commandMode":"sync","needOutput":True,"commissionId":str(uuid.uuid4())}
    r=requests.post(f'{ANCHOR}/enetos/v1/nodes/{sn}/shell/command',json=body,timeout=timeout)
    j=r.json(); return j['data'].get('commandStdout',j) if 'data' in j else j
print('cpe01 qos:',sh('0S89BZCJ3BYP0','sed -n "/^qos {/,/^}/p" /config/config.boot') or 'EMPTY')
