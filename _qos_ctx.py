# -*- coding: utf-8
import requests, uuid
ANCHOR='http://172.17.9.194:3000'
def sh(sn,cmd):
    body={"apiMode":"shell","commandLine":cmd,"commandMode":"sync","needOutput":True,
          "commissionId":str(uuid.uuid4())}
    r=requests.post(f'{ANCHOR}/enetos/v1/nodes/{sn}/shell/command',json=body,timeout=60)
    return r.json()['data']['commandStdout']
print('=== cpe01 around 60 ===')
print(sh('0S89BZCJ3BYP0','sed -n "58,70p" /config/config.boot'))
print('=== cpegw around 80 ===')
print(sh('0S6N8W23YXJ5N','sed -n "80,90p" /config/config.boot'))
