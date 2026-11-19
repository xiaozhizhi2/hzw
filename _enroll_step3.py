import paramiko, time
c=paramiko.SSHClient(); c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
c.connect('172.17.12.25',port=6188,username='enet',password='eNetinit@2135',timeout=15,allow_agent=False,look_for_keys=False)
ch=c.invoke_shell(width=200,height=50)
def read_until(idle=2,maxwait=120):
    buf='';start=time.time();last=time.time()
    while time.time()-start<maxwait:
        if ch.recv_ready(): buf+=ch.recv(65535).decode('utf-8','ignore');last=time.time()
        elif time.time()-last>=idle: break
        else: time.sleep(0.1)
    return buf
def send(line,idle=2,maxwait=120):
    ch.send(line+'\n'); return read_until(idle=idle,maxwait=maxwait)
read_until(idle=1)
# clear stale ztp
i,o,e=c.exec_command("sudo sed -i '/ -o auto_ztp/d' /etc/cron.d/cbc-crontab && sudo crontab /etc/cron.d/cbc-crontab; sudo pkill ztp; sudo rm -f /tmp/ztp_running_file"); o.read()
print(send('sudo ztp -o auto_ztp -v',idle=5,maxwait=150))
print(send('sudo ztp -S',idle=2))
c.close()
