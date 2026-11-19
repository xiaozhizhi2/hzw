import requests, pymysql, json, uuid
# node state
M='http://172.17.9.192:9205/enetxus/mgr/v2'
H={'Permissionarn':'[{"region":"*","accountId":"*","isName":true,"resource":"*"}]','OrganizationId':'*'}
node='01df4d8e-e4c7-4660-96c8-bd04c07ff963'
n=requests.get(f'{M}/nodes/{node}',headers=H,timeout=30).json()
print('NODE:',n.get('syncState'),n.get('onlineState'))
# device processes
B='http://172.17.9.194:3000'; SN='0S6M1M1M1AEXJGA'
def run(cmd,t=60):
    cid='diag-'+uuid.uuid4().hex[:10]
    r=requests.post(f'{B}/enetos/v1/nodes/{SN}/shell/command',json={'apiMode':'sync','commandLine':cmd,'commandMode':'sync','needOutput':True,'commissionId':cid},timeout=t)
    d=r.json().get('data',r.json())
    print('###',cmd); print(d.get('commandStdout','')[:2500]); print('ERR:',d.get('commandExeErr',''))
run('ps -ef | grep -E "commission|my_commit|vyshim|unionfs" | grep -v grep; echo NO_HUNG; ls -la /tmp/enet-configd-job.lock 2>&1')
