# -*- coding: utf-8 -*-
import requests, uuid
ANCHOR = "http://172.17.9.194:3000"


def sh(sn, cmd, timeout=60):
    body = {"apiMode": "shell", "commandLine": cmd, "commandMode": "sync",
            "needOutput": True, "commissionId": str(uuid.uuid4())}
    r = requests.post(f"{ANCHOR}/enetos/v1/nodes/{sn}/shell/command", json=body, timeout=timeout)
    j = r.json()
    return j["data"].get("commandStdout", j) if "data" in j else j


for sn in ("0S89BZCJ3BYP0", "0S6N8W23YXJ5N"):
    print("====", sn, "====")
    print("ls:", sh(sn, "ls -l /tmp/cg.sh /tmp/cg.out 2>&1"))
    print("cg.out tail:", sh(sn, "tail -n 8 /tmp/cg.out 2>&1"))
