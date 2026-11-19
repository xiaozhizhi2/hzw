# -*- coding: utf-8
import requests, uuid
ANCHOR='http://172.17.9.194:3000'; SN='0S6N8W23YXJ5N'
def sh(cmd):
    body={"apiMode":"shell","commandLine":cmd,"commandMode":"sync","needOutput":True,
          "commissionId":str(uuid.uuid4())}
    r=requests.post(f'{ANCHOR}/enetos/v1/nodes/{SN}/shell/command',json=body,timeout=60)
    return r.json()['data']['commandStdout']
print('=== interfaces ===')
print(sh('sed -n "44,81p" /config/config.boot'))
print('=== qos head ===')
print(sh('sed -n "82,160p" /config/config.boot'))
