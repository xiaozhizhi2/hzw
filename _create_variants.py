# -*- coding: utf-8 -*-
import json, requests, copy

BASE = "http://172.16.30.171:9203/enetxus/ecr-lcm/v2"
base_payload = json.load(open(r"D:\cbc\hzw\_payload_cpe01.json", encoding="utf-8")) if False else None

payload = {
    "name": "R-RNDTest-ECR-sharedcpe01",
    "applicant": "automate@test.com",
    "description": "CU-SDWAN shared CPE automated test",
    "platformName": "CBC",
    "platformId": "62f30ff8-9d9f-11f0-a13e-0242ac210007",
    "siteName": "SH406",
    "clustersId": 9,
    "clustersName": "SH406-RND",
    "imageVersion": "eNetOS-2308-R3P3-251230",
    "cloudType": 1,
    "userType": "R",
    "users": "RNDTest",
    "cpuNum": 2,
    "memorySize": 2048,
    "instanceTemplate": "2Core/2G",
    "vmConfigTemplateId": "1db7e77f-5a7a-11ed-a93a-0050568d69ef",
    "hardDiskSize": 10,
    "expiryDate": "2099-12-30T23:59:59Z",
    "autoRegister": True,
}

def eth_base():
    return {
        "ethNum": 0,
        "netBoxPrefixId": 19,
        "networkPrefix": "172.17.13.0/24",
        "networkGateway": "172.17.13.1",
        "vlanName": "SH406_RND_V82_Internet",
        "ipAddress": ["172.17.13.25/24"],
        "networkLineNumber": "101",
    }

variants = []
e = eth_base(); e["resourcesType"] = "Internet"; variants.append(("add resourcesType=Internet", [e]))
e2 = eth_base(); e2["resourcesType"] = "Internet"; e2["publicIpAddress"] = None; e2["bandwidth"] = None
e2["netBoxVlanId"] = None; e2["vlanId"] = None; variants.append(("full null fields", [e2]))

for label, eths in variants:
    p = copy.deepcopy(payload)
    p["ethNumBindIpAddress"] = eths
    r = requests.post(BASE + "/vms", json=p, timeout=30)
    print("### %s -> HTTP %s" % (label, r.status_code))
    print(r.text[:600])
    print()
