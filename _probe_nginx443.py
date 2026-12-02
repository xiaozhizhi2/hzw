# -*- coding: utf-8 -*-
import requests, urllib3
urllib3.disable_warnings()
b = "https://172.16.30.171"
paths = ["/", "/sdk", "/ui", "/vcenter", "/vcenter/", "/manager", "/vsphere-client",
         "/api", "/rest", "/nginx_status", "/status", "/health", "/v2", "/ecr",
         "/enetxus", "/cloud", "/vmware", "/portal", "/login", "/websso"]
for p in paths:
    try:
        r = requests.get(b + p, timeout=8, verify=False, allow_redirects=False)
        loc = r.headers.get("Location", "")
        print(p, "->", r.status_code, r.headers.get("Content-Type","").split(";")[0],
              ("loc="+loc if loc else ""), "srv=", r.headers.get("Server"))
    except Exception as e:
        print(p, "ERR", type(e).__name__)
