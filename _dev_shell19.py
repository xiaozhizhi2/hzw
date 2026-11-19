import requests, uuid
B='http://172.17.9.194:3000'; SN='0S6M1M1AEXJGA'
def run(cmd):
    cid='diag-'+uuid.uuid4().hex[:10]
    r=requests.post(f'{B}/enetos/v1/nodes/{SN}/shell/command',json={'apiMode':'sync','commandLine':cmd,'commandMode':'sync','needOutput':True,'commissionId':cid},timeout=60)
    print('###',cmd); d=r.json().get('data',r.json())
    print(d.get('commandStdout','')[:4500]); print('ERR:',d.get('commandExeErr',''))
run('systemctl status vyos-configd --no-pager 2>/dev/null | head -20; echo ===; journalctl -u vyos-configd --no-pager -n 30 2>/dev/null | tail -30')
