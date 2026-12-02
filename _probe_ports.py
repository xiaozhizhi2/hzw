# -*- coding: utf-8 -*-
import requests
ports = [9201,9202,9204,9205,9206,9207,9208,9210,9212,9214,9216,9217,9218,8080]
for p in ports:
    for scheme in ("http",):
        try:
            r = requests.get("http://172.16.30.171:%d/" % p, timeout=6, allow_redirects=False)
            body = r.text[:120].replace("\n"," ")
            print(p, r.status_code, r.headers.get("Content-Type","").split(";")[0], body)
        except Exception as e:
            print(p, type(e).__name__, str(e)[:60])
