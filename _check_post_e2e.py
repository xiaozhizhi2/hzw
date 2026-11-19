# -*- coding: utf-8
import requests, uuid
ANCHOR='http://172.17.9.194:3000'
def sh(sn,cmd):
    body={"apiMode":"shell","commandLine":cmd,"commandMode":"sync","needOutput":True,
          "commissionId":str(uuid.uuid4())}
    r=requests.post(f'{ANCHOR}/enetos/v1/nodes/{sn}/shell/command',json=body,timeout=60)
    j=r.json()
    return j['data'].get('commandStdout',j) if 'data' in j else j
for sn in ('0S89BZCJ3BYP0','0S6N8W23YXJ5N'):
    print('===',sn)
    print(sh(sn,'grep -nE "vif 30|qos|Rate-out" /config/config.boot | head -40; echo count=$(grep -cE "Rate-out" /config/config.boot)'))
