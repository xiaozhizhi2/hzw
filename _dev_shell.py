import requests, json, uuid
B='http://172.17.9.194:3000'
SN='0S6M1M1AEXJGA'
def run(cmd):
    cid='diag-'+uuid.uuid4().hex[:10]
    body={'apiMode':'sync','commandLine':cmd,'commandMode':'sync','needOutput':True,'commissionId':cid}
    r=requests.post(f'{B}/enetos/v1/nodes/{SN}/shell/command',json=body,timeout=60)
    print('###',cmd,'->',r.status_code)
    if r.status_code==200:
        d=r.json()
        data=d.get('data',d)
        if isinstance(data,dict):
            print('stdout:',data.get('commandStdout',''))
            print('stderr:',data.get('commandStderr',''))
            print('err:',data.get('commandExeErr',''))
        else: print(json.dumps(d,ensure_ascii=False)[:500])
    else: print(r.text[:300])
run('id; ls -la /tmp/ | head -30')
