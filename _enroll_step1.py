import paramiko, time
c=paramiko.SSHClient(); c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
c.connect('172.17.12.25',port=6188,username='enet',password='eNetinit@2135',timeout=15,allow_agent=False,look_for_keys=False)
def run(cmd,t=60):
    i,o,e=c.exec_command(cmd,timeout=t)
    out=o.read().decode(errors='replace'); err=e.read().decode(errors='replace')
    print('###',cmd); print(out); print(err); return out
# check ztp help
run('sudo ztp -h 2>&1 | head -40')
# trigger auto ztp
run('sudo ztp -o auto_ztp -v',t=120)
time.sleep(3)
run('sudo ztp -S')
c.close()
