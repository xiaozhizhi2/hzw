# -*- coding: utf-8
import requests, uuid
ANCHOR='http://172.17.9.194:3000'
def sh(sn,cmd,timeout=90):
    body={"apiMode":"shell","commandLine":cmd,"commandMode":"sync","needOutput":True,"commissionId":str(uuid.uuid4())}
    r=requests.post(f'{ANCHOR}/enetos/v1/nodes/{sn}/shell/command',json=body,timeout=timeout)
    j=r.json(); return j['data'].get('commandStdout',j) if 'data' in j else j
sn='0S6N8W23YXJ5N'
print(sh(sn,'cat /var/log/cbc/configd/commission_c160232f-352a-4de1-84f1-449c0b0660df.sh'))
print('===== command log 787aeccb =====')
print(sh(sn,'cat /var/log/cbc/configd/command_787aeccb-cfec-471e-91d3-5ab9d0fce0ef.log'))
