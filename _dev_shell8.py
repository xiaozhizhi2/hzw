import requests, uuid
B='http://172.17.9.194:3000'; SN='0S6M1M1AEXJGA'
def run(cmd):
    cid='diag-'+uuid.uuid4().hex[:10]
    r=requests.post(f'{B}/enetos/v1/nodes/{SN}/shell/command',json={'apiMode':'sync','commandLine':cmd,'commandMode':'sync','needOutput':True,'commissionId':cid},timeout=60)
    print('###',cmd); d=r.json().get('data',r.json())
    print(d.get('commandStdout','')[:4000]); print('ERR:',d.get('commandExeErr',''))
run('for i in 6296155 6296165 6296158 6296159 6296164; do echo "== $i =="; grep $i /proc/net/unix; done')
run('ss -x -p 2>/dev/null | grep -E "629615|629616" | head -20')
