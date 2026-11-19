import requests
B='http://172.17.9.194:3000'; SN='0S6M1M1AEXJGA'
b64=open(r'D:\cbc\hzw\_b64.txt').read().strip()
def run(cmd,t=120):
    import uuid
    cid='diag-'+uuid.uuid4().hex[:10]
    r=requests.post(f'{B}/enetos/v1/nodes/{SN}/shell/command',json={'apiMode':'sync','commandLine':cmd,'commandMode':'sync','needOutput':True,'commissionId':cid},timeout=t)
    d=r.json().get('data',r.json())
    return d.get('commandStdout',''),d.get('commandExeErr',''),d.get('commandStderr','')
out,err,se=run(f"echo {b64} | base64 -d > /tmp/find_bad_node.py && echo WROTE && wc -l /tmp/find_bad_node.py")
print(out,err)
out,err,se=run('/usr/bin/python3 /tmp/find_bad_node.py',t=120)
print('OUT:',out); print('ERR:',err); print('STDERR:',se[:2000])
