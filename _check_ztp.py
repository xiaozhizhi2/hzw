import paramiko
c=paramiko.SSHClient(); c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
c.connect('172.17.12.25',port=6188,username='enet',password='eNetinit@2135',timeout=15,allow_agent=False,look_for_keys=False)
def run(cmd,t=30):
    i,o,e=c.exec_command(cmd,timeout=t); print('###',cmd); print(o.read().decode(errors='replace')); print(e.read().decode(errors='replace'))
run('sudo ztp -S')
run('ps aux | grep -i ztp | grep -v grep')
c.close()
