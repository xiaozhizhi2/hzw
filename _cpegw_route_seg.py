# -*- coding: utf-8 -*-
import requests, uuid
ANCHOR = "http://172.17.9.194:3000"
body = {"apiMode": "shell", "commandLine": "sed -n '55,85p' /config/config.boot",
        "commandMode": "sync", "needOutput": True, "commissionId": str(uuid.uuid4())}
r = requests.post(f"{ANCHOR}/enetos/v1/nodes/0S6N8W23YXJ5N/shell/command",
                  json=body, timeout=60)
print(r.json()["data"]["commandStdout"])
