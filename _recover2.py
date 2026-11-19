import requests, uuid
B='http://172.17.9.194:3000'; SN='0S6M1M1AEXJGA'
def run(cmd,t=60):
    cid='diag-'+uuid.uuid4().hex[:10]
    r=requests.post(f'{B}/enetos/v1/nodes/{SN}/shell/command',json={'apiMode':'sync','commandLine':cmd,'commandMode':'sync','needOutput':True,'commissionId':cid},timeout=t)
    d=r.json().get('data',r.json())
    print('###',cmd); print(d.get('commandStdout','')[:2500]); print('ERR:',d.get('commandExeErr',''))
# 1. kill hung commit tree (leaf first)
run('kill -9 1112842 1112841 1112827 1111542 2>&1; sleep 2; echo KILLED')
# 2. restart vyos-configd to clear zmq deadlock
run('systemctl restart vyos-configd; sleep 2; systemctl is-active vyos-configd')
# 3. unmount unionfs and remove stale session dirs
run('umount -f /opt/vyatta/config/tmp/new_config_1111542 2>&1; sleep 1; kill -9 1111566 2>/dev/null; rm -rf /opt/vyatta/config/tmp/changes_only_1111542 /opt/vyatta/config/tmp/new_config_1111542 /opt/vyatta/config/tmp/tmp_1111542; echo CLEANED')
# 4. ensure lock removed
run('rm -f /tmp/enet-configd-job.lock; ls -la /tmp/enet-configd-job.lock 2>&1')
