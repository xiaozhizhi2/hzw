import requests, uuid
B='http://172.17.9.194:3000'; SN='0S6M1M1AEXJGA'
def run(cmd):
    cid='diag-'+uuid.uuid4().hex[:10]
    r=requests.post(f'{B}/enetos/v1/nodes/{SN}/shell/command',json={'apiMode':'sync','commandLine':cmd,'commandMode':'sync','needOutput':True,'commissionId':cid},timeout=60)
    print('###',cmd); d=r.json().get('data',r.json())
    print(d.get('commandStdout','')[:4000]); print('ERR:',d.get('commandExeErr',''))
run('sed -n "150,230p" /usr/libexec/vyos/conf_mode/system_host-name.py')
run('cat /proc/1112842/wchan; echo; ls -l /proc/1112842/fd 2>/dev/null; cat /proc/1112842/stack 2>/dev/null | head')
run('ps -ef | grep -iE "hostsd|hosts" | grep -v grep; ls -la /run/vyos* 2>/dev/null; ls -la /var/run/vyos* 2>/dev/null')
