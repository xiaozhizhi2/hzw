# -*- coding: utf-8 -*-
import json, requests

BASE = "http://172.16.30.171:9203/enetxus/ecr-lcm/v2"
TPL_2C2G = "1db7e77f-5a7a-11ed-a93a-0050568d69ef"

def eth(eth_num, prefix_id, prefix, ips, line_no):
    return {
        "ethNum": eth_num,
        "netBoxPrefixId": prefix_id,
        "networkPrefix": prefix,
        "ipAddress": ips,
        "networkLineNumber": line_no,
    }

def build(name, disk, eths):
    return {
        "name": name,
        "applicant": "automate@test.com",
        "description": "CU-SDWAN shared CPE automated test",
        "clustersId": 9,
        "clustersName": "SH406-RND",
        "imageVersion": "eNetOS-2308-R3P3-251230",
        "instanceTemplateId": TPL_2C2G,
        "disk": disk,
        "users": "RNDTest",
        "expiryDate": "2099-12-30T23:59:59Z",
        "autoRegister": False,
        "ethNumBindIpAddressId": eths,
    }

cpe01 = build(
    "R-RNDTest-ECR-sharedcpe01", 10,
    [eth(0, 19, "172.17.13.0/24", ["172.17.13.28/24"], "101")],
)
print(json.dumps(cpe01, ensure_ascii=False))
r = requests.post(BASE + "/vms", json=cpe01, timeout=150)
print("=== HTTP", r.status_code, "===")
print(r.text[:2000])
