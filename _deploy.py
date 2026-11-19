import sys, base64, requests, uuid
B='http://172.17.9.194:3000'; SN='0S6M1M1AEXJGA'
local=sys.argv[1]; remote='/tmp/'+local.split('\\')[-1]
b64=base64.b64encode(open(local,'rb').read()).decode()
def run(cmd,t=120):
    cid='diag-'+uuid.uuid4().hex[:10]
    r=requests.post(f'{B}/enetos/v1/nodes/{SN}/shell/command',json={'apiMode':'sync','commandLine':cmd,'commandMode':'sync','needOutput':True,'commissionId':cid},timeout=t)
    return r.json().get('data',r.json())
print(run(f"echo {b64} | base64 -d > {remote} && echo OK"))
d=run(f'/usr/bin/python3 {remote}',t=180)
print('OUT:',d.get('commandStdout','')); print('ERR:',d.get('commandExeErr','')); print('STDERR:',d.get('commandStderr','')[:2500])
