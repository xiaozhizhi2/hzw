# -*- coding: utf-8 -*-
import paramiko, socket

ip = "172.17.13.40"
candidates = [
    ("enet", "eNetinit@2135"),
    ("enet", "enet"),
    ("enet", "eNetOS@2135"),
    ("enet", "admin"),
    ("admin", "admin"),
]
for user, pwd in candidates:
    t = paramiko.Transport((ip, 6188))
    try:
        t.connect(username=user, password=pwd)
        print("SUCCESS", user, pwd)
        t.close()
        break
    except paramiko.AuthenticationException:
        print("auth fail", user, pwd)
        t.close()
    except Exception as e:
        print("error", user, type(e).__name__, str(e)[:80])
        try: t.close()
        except: pass
