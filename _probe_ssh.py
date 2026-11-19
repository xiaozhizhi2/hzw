import socket
for host in ['172.17.9.192','172.17.9.191','172.17.9.193']:
    for port in (22,2375,2376):
        s=socket.socket(); s.settimeout(2)
        try: s.connect((host,port)); print(host,port,'open')
        except Exception as e: print(host,port,'closed')
        finally: s.close()
