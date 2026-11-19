# -*- coding: utf-8
import requests, uuid, json
ANCHOR='http://172.17.9.194:3000'
SN='0S6N8W23YXJ5N'
def sh(cmd):
    body={"apiMode":"shell","commandLine":cmd,"commandMode":"sync","needOutput":True,
          "commissionId":str(uuid.uuid4())}
    r=requests.post(f'{ANCHOR}/enetos/v1/nodes/{SN}/shell/command',json=body,timeout=90)
    try:
        j=r.json()
        return j.get('data',{}).get('output') or j.get('data') or j
    except Exception:
        return r.text
print(sh('journalctl -u vyos-configd --no-pager -n 40 | tail -40'))
