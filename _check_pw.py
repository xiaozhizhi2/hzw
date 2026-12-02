# -*- coding: utf-8 -*-
import paramiko
for ip in ["172.17.13.40", "172.17.13.41"]:
    t = paramiko.Transport((ip, 6188))
    try:
        t.connect(username="enet", password="eNetinit@2135")
        print(ip, "OK")
        t.close()
    except paramiko.AuthenticationException:
        print(ip, "AUTH FAIL")
        t.close()
    except Exception as e:
        print(ip, type(e).__name__, str(e)[:60])
        try: t.close()
        except: pass
