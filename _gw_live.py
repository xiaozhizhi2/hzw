# -*- coding: utf-8
import requests, uuid
ANCHOR='http://172.17.9.194:3000'; SN='0S6N8W23YXJ5N'
def sh(cmd):
    body={"apiMode":"shell","commandLine":cmd,"commandMode":"sync","needOutput":True,
          "commissionId":str(uuid.uuid4())}
    r=requests.post(f'{ANCHOR}/enetos/v1/nodes/{SN}/shell/command',json=body,timeout=60)
    j=r.json()
    return j['data'].get('commandStdout', j) if 'data' in j else j
print('config.boot mtime:')
print(sh('stat -c "%y" /config/config.boot'))
print('--- live qos interfaces ---')
print(sh('/opt/vyatta/bin/vyatta-op-cmd-wrapper show qos 2>&1 | head -20'))
print('--- live vif ---')
print(sh('ip -br link show type vlan 2>/dev/null; ip -br addr | grep 3001'))
