import requests, uuid
B='http://172.17.9.194:3000'; SN='0S6M1M1AEXJGA'
def run(cmd,t=60):
    cid='diag-'+uuid.uuid4().hex[:10]
    r=requests.post(f'{B}/enetos/v1/nodes/{SN}/shell/command',json={'apiMode':'sync','commandLine':cmd,'commandMode':'sync','needOutput':True,'commissionId':cid},timeout=t)
    d=r.json().get('data',r.json())
    print('###',cmd); print(d.get('commandStdout','')[:3500]); print('ERR:',d.get('commandExeErr',''))
run('python3 -c "import json;d=json.load(open(\'/var/log/cbc/configd/commission_75875bec-ed9b-42ef-985f-937aafa6918c.log\'));print({k:v for k,v in d.items() if k!=\'commandList\'})"')
run('journalctl -u vyos-configd --no-pager 2>/dev/null | grep -iE "non-existent|error|Traceback|Started|restart" | tail -20')
