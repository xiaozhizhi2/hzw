# -*- coding: utf-8 -*-
import paramiko
ip = "172.17.13.41"
t = paramiko.Transport((ip, 6188))
t.connect(username="enet", password="eNetinit@2135")
ch = t.open_session()
ch.settimeout(15)
for cmd in ["ip -o link show", "show interfaces ethernet"]:
    ch.send(cmd + "\n")
    out = b""
    while True:
        try:
            data = ch.recv(4096)
            if not data:
                break
            out += data
            if b"#" in data or b"$" in data:
                break
        except Exception:
            break
    print("### ", cmd)
    print(out.decode("utf-8", "ignore")[:2500])
t.close()
