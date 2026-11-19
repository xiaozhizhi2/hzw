# -*- coding: utf-8 -*-
import requests, time
MGR = "http://172.17.9.192:9205/enetxus/mgr/v2"
H = {"Permissionarn": '[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
     "OrganizationId": "*", "Content-Type": "application/json"}
NODES = ["eccb19cd-9fba-4b2d-a98d-6905ee375a11", "394cd95a-3ab3-46be-8e93-dd136915b53a"]


def req(method, url, **kw):
    for i in range(4):
        try:
            return requests.request(method, url, headers=H, timeout=30, **kw)
        except requests.exceptions.RequestException as e:
            print("  retry", i, type(e).__name__)
            time.sleep(6)
    return None


for n in NODES:
    r = req("POST", f"{MGR}/config/nodes/{n}/synchronization",
            json={"additionalInfo": None})
    print("sync triggered", n, r.status_code if r else "FAILED")

deadline = time.time() + 280
while time.time() < deadline:
    states = []
    for n in NODES:
        r = req("GET", f"{MGR}/nodes/{n}")
        states.append(r.json().get("syncState") if r else "?")
    print(states)
    if all(s == "Synchronized" for s in states):
        print("ALL SYNCED")
        break
    time.sleep(8)
