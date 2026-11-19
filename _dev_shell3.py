import requests, uuid
B='http://172.17.9.194:3000'; SN='0S6M1M1AEXJGA'
def run(cmd):
    cid='diag-'+uuid.uuid4().hex[:10]
    r=requests.post(f'{B}/enetos/v1/nodes/{SN}/shell/command',json={'apiMode':'sync','commandLine':cmd,'commandMode':'sync','needOutput':True,'commissionId':cid},timeout=60)
    print('###',cmd); d=r.json().get('data',r.json())
    print(d.get('commandStdout','')); print('ERR:',d.get('commandExeErr',''))
run('ps -ef --forest | grep -A30 -B2 "1111542" | grep -v grep')
run('for p in 1111542 1111566 1112827 1112861; do echo "== $p =="; cat /proc/$p/status 2>/dev/null | grep -E "State|Name"; cat /proc/$p/wchan 2>/dev/null; echo; done')
