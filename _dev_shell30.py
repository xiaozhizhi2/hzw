import requests, uuid
B='http://172.17.9.194:3000'; SN='0S6M1M1AEXJGA'
def run(cmd,t=60):
    cid='diag-'+uuid.uuid4().hex[:10]
    r=requests.post(f'{B}/enetos/v1/nodes/{SN}/shell/command',json={'apiMode':'sync','commandLine':cmd,'commandMode':'sync','needOutput':True,'commissionId':cid},timeout=t)
    d=r.json().get('data',r.json())
    print('###',cmd); print(d.get('commandStdout','')[:3500]); print('ERR:',d.get('commandExeErr',''))
run('strings /opt/vyatta/sbin/my_cli_shell_api | grep -iE "getSessionEnv|VYATTA_.*PID|VYATTA_.*ID|^id$|setupSession" -A2 | head -40')
run('strings /opt/vyatta/sbin/my_cli_shell_api | grep "getSessionEnv" -B5 -A10')
