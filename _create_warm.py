# -*- coding: utf-8 -*-
import json, time, requests

BASE = "http://172.16.30.171:9203/enetxus/ecr-lcm/v2"
TPL_2C2G = "1db7e77f-5a7a-11ed-a93a-0050568d69ef"
S = requests.Session()


def warm(path, params, tries=8):
    """连续打直到快速成功，完成预热。"""
    for i in range(tries):
        t0 = time.time()
        try:
            r = S.get(BASE + path, params=params, timeout=45)
            dt = time.time() - t0
            if r.status_code == 200 and dt < 10:
                print("warm ok", params, "%.1fs" % dt)
                return r.json()
            print("warm slow", params, "%.1fs" % dt)
        except Exception as e:
            print("warm timeout", params, type(e).__name__)
    return None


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


def create(payload, tries=6):
    for i in range(tries):
        # 每次创建前先预热，保证 netbox 缓存热
        warm("/cloud/sites/SH406", {"type": 2})
        warm("/cloud/sites/SH406", {"type": 1, "prefixId": 19})
        t0 = time.time()
        try:
            r = S.post(BASE + "/vms", json=payload, timeout=120)
            print("POST try%d -> %s %.1fs %s" % (i, r.status_code, time.time()-t0, r.text[:300]))
            if r.status_code == 201:
                return r.json()
        except Exception as e:
            print("POST error", type(e).__name__)
    return None


cpe01 = build("R-RNDTest-ECR-sharedcpe01", 10,
              [eth(0, 19, "172.17.13.0/24", ["172.17.13.28/24"], "101")])
res = create(cpe01)
print("RESULT:", json.dumps(res, ensure_ascii=False) if res else None)
