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
    script="echo '### test qos (should be empty/only gw baseline) ###'; sed -n '/^qos {/,/^}/p' /config/config.boot | grep -E '300[0-9]|301[0-9]'; echo '### 10.251 route (should be empty) ###'; grep '10.251' /config/config.boot; echo END"
    b64=base64.b64encode(script.encode()).decode()
    sh(sn,f'echo {b64}|base64 -d > /tmp/vf.sh && nohup bash /tmp/vf.sh > /tmp/vf.out 2>&1 &')
time.sleep(12)
for sn in ('0S89BZCJ3BYP0','0S6N8W23YXJ5N'):
    print('=====',sn); print(sh(sn,'cat /tmp/vf.out'))
