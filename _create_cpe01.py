# -*- coding: utf-8 -*-
import json, requests

BASE = "http://172.16.30.171:9203/enetxus/ecr-lcm/v2"
PLATFORM_ID = "62f30ff8-9d9f-11f0-a13e-0242ac210007"
TPL_2C2G = "1db7e77f-5a7a-11ed-a93a-0050568d69ef"
EXPIRY = "2099-12-30T23:59:59Z"

def eth(eth_num, prefix_id, prefix, gw, vlan, ips, line_no):
    return {
        "ethNum": eth_num,
        "netBoxPrefixId": prefix_id,
        "networkPrefix": prefix,
        "networkGateway": gw,
        "vlanName": vlan,
        "ipAddress": ips,
        "networkLineNumber": line_no,
    }

def build(name, hostname, disk, eths):
    return {
        "name": name,
        "applicant": "automate@test.com",
        "description": "CU-SDWAN shared CPE automated test - %s" % hostname,
        "platformName": "CBC",
        "platformId": PLATFORM_ID,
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
        "vmConfigTemplateId": TPL_2C2G,
        "hardDiskSize": disk,
        "expiryDate": EXPIRY,
        "autoRegister": True,
        "ethNumBindIpAddress": eths,
    }

cpe01 = build(
    "R-RNDTest-ECR-sharedcpe01", "sharedcpe01", 10,
    [eth(0, 19, "172.17.13.0/24", "172.17.13.1", "SH406_RND_V82_Internet",
         ["172.17.13.25/24"], "101")],
)

print("=== POST payload ===")
print(json.dumps(cpe01, ensure_ascii=False, indent=1))
r = requests.post(BASE + "/vms", json=cpe01, timeout=30)
print("=== HTTP", r.status_code, "===")
print(r.text[:2000])
