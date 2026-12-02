# -*- coding: utf-8 -*-
import sys, io, json, requests
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
url = "http://172.16.30.174:3000/enetos/v1/nodes/0SCTS6DZ2WPBG/shell/command"
body = {"apiMode": "shell", "commandLine": "echo hi", "commandMode": "sync",
        "needOutput": True, "commissionId": "x"}
r = requests.post(url, json=body, timeout=15)
print("status:", r.status_code)
print(r.text[:600])
