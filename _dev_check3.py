# -*- coding: utf-8
import requests, uuid, base64, time
ANCHOR='http://172.17.9.194:3000'
def sh(sn,cmd,timeout=90):
    body={"apiMode":"shell","commandLine":cmd,"commandMode":"sync","needOutput":True,
          "commissionId":str(uuid.uuid4())}
    r=requests.post(f'{ANCHOR}/enetos/v1/nodes/{sn}/shell/command',json=body,timeout=timeout)
    j=r.json()
    return j['data'].get('commandStdout',j) if 'data' in j else j
for sn in ('0S89BZCJ3BYP0','0S6N8W23YXJ5N'):
    script="echo '### qos block ###'; sed -n '/^qos {/,/^}/p' /config/config.boot; echo '### protocol routes ###'; grep -n 'route [0-9]' /config/config.boot"
    b64=base64.b64encode(script.encode()).decode()
    sh(sn,f'echo {b64}|base64 -d > /tmp/chk3.sh && nohup bash /tmp/chk3.sh > /tmp/chk3.out 2>&1 &')
time.sleep(12)
for sn in ('0S89BZCJ3BYP0','0S6N8W23YXJ5N'):
    print('=====',sn); print(sh(sn,'cat /tmp/chk3.out'))
