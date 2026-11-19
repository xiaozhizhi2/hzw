import requests, pymysql, json, uuid
B='http://172.17.9.194:3000'; SN='0S6M1M1M1AEXJGA'
def run(cmd,t=60):
    cid='diag-'+uuid.uuid4().hex[:10]
    r=requests.post(f'{B}/enetos/v1/nodes/{SN}/shell/command',json={'apiMode':'sync','commandLine':cmd,'commandMode':'sync','needOutput':True,'commissionId':cid},timeout=t)
    d=r.json().get('data',r.json())
    print('###',cmd); print('OUT:',d.get('commandStdout','')[:1500]); print('ERR:',d.get('commandExeErr',''))
run('test -f /tmp/enet-configd-job.lock && echo LOCK_EXISTS || echo NO_LOCK')
run('ps -ef | grep -E "configd|vyos" | grep -v grep | head -30')
