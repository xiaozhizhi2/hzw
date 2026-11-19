import requests, uuid
B='http://172.17.9.194:3000'; SN='0S6M1M1AEXJGA'
def run(cmd):
    cid='diag-'+uuid.uuid4().hex[:10]
    r=requests.post(f'{B}/enetos/v1/nodes/{SN}/shell/command',json={'apiMode':'sync','commandLine':cmd,'commandMode':'sync','needOutput':True,'commissionId':cid},timeout=60)
    print('###',cmd); d=r.json().get('data',r.json())
    print(d.get('commandStdout','')[:4500]); print('ERR:',d.get('commandExeErr',''))
run('ls -l /proc/1112842/exe; cat /proc/1112842/cmdline | tr "\\0" " "; echo; ls -l /proc/1112842/fd | grep -iE "sock|file"')
run('ls -la /var/tmp/initial_in_commit 2>/dev/null; cat /var/tmp/initial_in_commit 2>/dev/null | head')
