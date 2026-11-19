# -*- coding: utf-8
import requests, uuid
ANCHOR='http://172.17.9.194:3000'
def sh(sn,cmd,timeout=90):
    body={"apiMode":"shell","commandLine":cmd,"commandMode":"sync","needOutput":True,"commissionId":str(uuid.uuid4())}
    r=requests.post(f'{ANCHOR}/enetos/v1/nodes/{sn}/shell/command',json=body,timeout=timeout)
    j=r.json(); return j['data'].get('commandStdout',j) if 'data' in j else j
sn='0S6N8W23YXJ5N'
print(sh(sn,'grep -i -A10 "1ce36308-d9fe" /var/log/cbc/configd/configd.log | tail -25'))
print('=====')
print(sh(sn,'grep -i -A10 "c160232f-352a" /var/log/cbc/configd/configd.log | tail -30'))
