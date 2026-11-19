# -*- coding: utf-8 -*-
import requests, uuid, json
ANCHOR = "http://172.17.9.194:3000"
sn = "0S89BZCJ3BYP0"
for cmd in ["grep CLEANUP_DONE /tmp/cg.out",
            "grep CLEANUP_DONE /tmp/cg.out; echo RC=$?",
            "tail -n 2 /tmp/cg.out"]:
    body = {"apiMode": "shell", "commandLine": cmd, "commandMode": "sync",
            "needOutput": True, "commissionId": str(uuid.uuid4())}
    r = requests.post(f"{ANCHOR}/enetos/v1/nodes/{sn}/shell/command", json=body, timeout=60)
    print("CMD:", cmd)
    print(json.dumps(r.json(), ensure_ascii=False, indent=1)[:900])
    print("-" * 40)
