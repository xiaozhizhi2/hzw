import socket
for host in ('172.17.12.25','172.17.9.194'):
    for port in (22,3000,443,8080,1988):
        s=socket.socket(); s.settimeout(2)
        try: s.connect((host,port)); print(host,port,'OPEN')
        except Exception as e: print(host,port,'closed')
        finally: s.close()
