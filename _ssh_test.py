import paramiko, sys
c=paramiko.SSHClient(); c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
try:
    c.connect('172.17.12.25',port=6188,username='enet',password='eNetinit@2135',timeout=15,allow_agent=False,look_for_keys=False)
    for cmd in ['whoami','sudo ztp -S','ip -brief addr show eth0']:
        i,o,e=c.exec_command(cmd,timeout=20)
        print('###',cmd); print(o.read().decode(errors='replace')); print(e.read().decode(errors='replace'))
except Exception as ex:
    print('ERR',type(ex).__name__,ex)
finally:
    c.close()
