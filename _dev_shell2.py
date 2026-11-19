import requests, uuid
B='http://172.17.9.194:3000'; SN='0S6M1M1AEXJGA'
def run(cmd):
    cid='diag-'+uuid.uuid4().hex[:10]
    r=requests.post(f'{B}/enetos/v1/nodes/{SN}/shell/command',json={'apiMode':'sync','commandLine':cmd,'commandMode':'sync','needOutput':True,'commissionId':cid},timeout=60)
    print('###',cmd); d=r.json().get('data',r.json())
    print(d.get('commandStdout','')); print('ERR:',d.get('commandExeErr',''),'STDERR:',d.get('commandStderr',''))
run('cat /tmp/enet-configd-job.lock; echo ===STDOUT===; cat /tmp/vyatta-stdout-1880270633; echo ===STDERR===; cat /tmp/vyatta-stderr-3508752921')
run('ps aux | grep -E "commit|configd|vyatta|sg " | grep -v grep')
