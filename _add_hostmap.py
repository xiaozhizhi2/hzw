import paramiko
c=paramiko.SSHClient(); c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
c.connect('172.17.12.25',port=6188,username='enet',password='eNetinit@2135',timeout=15,allow_agent=False,look_for_keys=False)
def run(cmd,t=60):
    i,o,e=c.exec_command(cmd,timeout=t); out=o.read().decode(errors='replace'); err=e.read().decode(errors='replace'); print('###',cmd[:60]); print(out); print(err); return out
# inspect current static mappings via op wrapper
run('/opt/vyatta/bin/vyatta-op-cmd-wrapper show configuration commands 2>&1 | grep -i static-host')
# add host mappings via configure session
script="""configure
set system static-host-mapping host-name gr-dev.cbccom.cn inet '172.17.9.191'
set system static-host-mapping host-name enetmanager-dev.cbccom.cn inet '172.17.9.192'
commit
save
exit
"""
import tempfile
# feed via vbash
run("vbash -s <<'EOF'\n"+script+"EOF",t=90)
run('getent hosts gr-dev.cbccom.cn; getent hosts enetmanager-dev.cbccom.cn')
c.close()
