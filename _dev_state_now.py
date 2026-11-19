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
    script="echo '### vif ###'; grep -n 'vif ' /config/config.boot; echo '### static routes ###'; sed -n '/protocols {/,/^}/p' /config/config.boot | grep -n 'route '; echo '### qos intf ###'; grep -n 'interface eth' /config/config.boot | grep 30; echo END"
    b64=base64.b64encode(script.encode()).decode()
    sh(sn,f'echo {b64}|base64 -d > /tmp/ds.sh && nohup bash /tmp/ds.sh > /tmp/ds.out 2>&1 &')
time.sleep(12)
for sn in ('0S89BZCJ3BYP0','0S6N8W23YXJ5N'):
    print('=====',sn); print(sh(sn,'cat /tmp/ds.out'))
