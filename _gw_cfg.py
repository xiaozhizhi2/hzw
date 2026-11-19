# -*- coding: utf-8
import requests, uuid
ANCHOR='http://172.17.9.194:3000'; SN='0S6N8W23YXJ5N'
def sh(cmd):
    body={"apiMode":"shell","commandLine":cmd,"commandMode":"sync","needOutput":True,
          "commissionId":str(uuid.uuid4())}
    r=requests.post(f'{ANCHOR}/enetos/v1/nodes/{SN}/shell/command',json=body,timeout=90)
    return r.json()['data']['commandStdout']
print(sh('grep -n "3001\\|eth1_3001\\|traffic-policy\\|shaper" /config/config.boot | head -40'))
print('=== qos block ===')
print(sh('sed -n "99,180p" /config/config.boot'))
