# -*- coding: utf-8 -*-
import requests, time
MGR = "http://172.17.9.192:9205/enetxus/mgr/v2"
H = {"Permissionarn": '[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
     "OrganizationId": "*", "Content-Type": "application/json"}
NODES = [("eccb19cd-9fba-4b2d-a98d-6905ee375a11", "cpe01"),
         ("394cd95a-3ab3-46be-8e93-dd136915b53a", "cpegw")]


def get(path):
    return requests.get(f"{MGR}/{path}", headers=H, timeout=20).json()["rows"]


def delete(path):
    r = requests.delete(f"{MGR}/{path}", headers=H, timeout=60)
    return r.status_code


for node, name in NODES:
    print(f"==== {name} ====")
    B = f"config/nodes/{node}"
    # 1) shaper bindings
    for b in get(f"{B}/qos/shaper-policies/bindings"):
        print("  binding", delete(f"{B}/qos/shaper-policies/bindings/{b['id']}"))
    # 2) shapers
    for s in get(f"{B}/qos/shaper-policies"):
        print("  shaper", s.get("name"), delete(f"{B}/qos/shaper-policies/{s['id']}"))
    # 3) routes
    for r in get(f"{B}/routes"):
        print("  route", delete(f"{B}/routes/{r['id']}"))
    # 4) smartpath policies
    for p in get(f"{B}/enet-smartpaths/policies"):
        print("  sp-policy", p.get("name"), delete(f"{B}/enet-smartpaths/policies/{p['id']}"))
    # 5) smartpath paths
    for p in get(f"{B}/enet-smartpaths/paths"):
        print("  sp-path", p.get("name"), delete(f"{B}/enet-smartpaths/paths/{p['id']}"))
    # 6) vlan 子接口
    for e in get(f"{B}/interfaces/ethernets"):
        if e.get("vlan"):
            print("  vif", e.get("fullName"), delete(f"{B}/interfaces/ethernets/{e['id']}"))
    time.sleep(2)
