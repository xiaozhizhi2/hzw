# -*- coding: utf-8 -*-
import requests, urllib3
urllib3.disable_warnings()
b = "https://172.16.30.171"
for p in ["/sdk/vimServiceVersions.xml", "/rest/vcenter/version", "/api/vcenter/version", "/ui/", "/"]:
    try:
        r = requests.get(b + p, timeout=12, verify=False)
        print(p, "->", r.status_code, r.headers.get("Content-Type"), "len", len(r.content))
        if "vimService" in p or r.headers.get("Content-Type","").startswith("application/json"):
            print("   ", r.text[:300])
    except Exception as e:
        print(p, "ERR", type(e).__name__, str(e)[:100])
