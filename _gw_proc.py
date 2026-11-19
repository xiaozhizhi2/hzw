# -*- coding: utf-8
import requests, uuid
ANCHOR='http://172.17.9.194:3000'; SN='0S6N8W23YXJ5N'
def sh(cmd):
    body={"apiMode":"shell","commandLine":cmd,"commandMode":"sync","needOutput":True,
          "commissionId":str(uuid.uuid4())}
    r=requests.post(f'{ANCHOR}/enetos/v1/nodes/{SN}/shell/command',json=body,timeout=60)
    j=r.json()
    return j['data'].get('commandStdout', j) if 'data' in j else j
print(sh('ps aux | grep -E "clean.sh|my_commit|configd" | grep -v grep'))
print('--- lock ---')
y=sh('ls -la /opt/vyatta/config/active/ 2>/dev/null | head; ls /var/run/vyatta* 2>/dev/null')
print(y)
