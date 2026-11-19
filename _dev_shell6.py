import requests, uuid
B='http://172.17.9.194:3000'; SN='0S6M1M1AEXJGA'
def run(cmd):
    cid='diag-'+uuid.uuid4().hex[:10]
    r=requests.post(f'{B}/enetos/v1/nodes/{SN}/shell/command',json={'apiMode':'sync','commandLine':cmd,'commandMode':'sync','needOutput':True,'commissionId':cid},timeout=60)
    print('###',cmd); d=r.json().get('data',r.json())
    print(d.get('commandStdout','')[:4000]); print('ERR:',d.get('commandExeErr',''))
run('cat /proc/685/wchan; echo; cat /proc/685/status | grep State; ls -l /proc/685/fd | grep -vE "pipe|/dev/null"')
run('ss -x -p 2>/dev/null | grep -E "6295094|hostsd" | head; echo ---; cat /proc/net/unix | grep -E "6295094|hostsd"')
run('sed -n "1,80p" /usr/lib/python3/dist-packages/vyos/hostsd_client.py')
