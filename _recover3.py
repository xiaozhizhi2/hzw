import requests, uuid
B='http://172.17.9.194:3000'; SN='0S6M1M1AEXJGA'
def run(cmd,t=60):
    cid='diag-'+uuid.uuid4().hex[:10]
    r=requests.post(f'{B}/enetos/v1/nodes/{SN}/shell/command',json={'apiMode':'sync','commandLine':cmd,'commandMode':'sync','needOutput':True,'commissionId':cid},timeout=t)
    d=r.json().get('data',r.json())
    print('###',cmd); print(d.get('commandStdout','')[:3000]); print('ERR:',d.get('commandExeErr',''))
run('ps -ef | grep -E "commission|my_commit|vyshim|unionfs" | grep -v grep; echo NO_HUNG')
run('ls /opt/vyatta/config/tmp/; echo ---; ip -d link show; echo ---; ip addr show eth0')
