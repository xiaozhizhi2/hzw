import paramiko, time, re
c=paramiko.SSHClient(); c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
c.connect('172.17.12.25',port=6188,username='enet',password='eNetinit@2135',timeout=15,allow_agent=False,look_for_keys=False)
ch=c.invoke_shell(width=200,height=50)
def read_until(prompt_re=None,idle=1.5,maxwait=30):
    buf=''; start=time.time(); last=time.time()
    while time.time()-start<maxwait:
        if ch.recv_ready():
            buf+=ch.recv(65535).decode('utf-8','ignore'); last=time.time()
        elif time.time()-last>=idle:
            break
        else: time.sleep(0.1)
    return buf
read_until(idle=1)
def send(line,wait=2):
    ch.send(line+'\n'); time.sleep(wait); return read_until(idle=1.5)
cmds=[
 "configure",
 "set system static-host-mapping host-name gr-dev.cbccom.cn inet '172.17.9.191'",
 "set system static-host-mapping host-name enetmanager-dev.cbccom.cn inet '172.17.9.192'",
 "commit",
 "save",
 "exit",
]
for cmd in cmds:
    out=send(cmd,wait=1)
    print('###',cmd); print(out)
# verify resolution via exec
i,o,e=c.exec_command('getent hosts gr-dev.cbccom.cn; getent hosts enetmanager-dev.cbccom.cn')
print(o.read().decode()); print(e.read().decode())
c.close()
