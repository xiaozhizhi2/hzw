# -*- coding: utf-8 -*-
import io, sys

BLOCKS = {
    "config.py.dev": {
        "anchor": '# MGR API BASE URL\nMGR_BASE_URL="http://172.17.9.192:9205/enetxus/mgr/v2"\n',
        "add": (
            '# CU-SDWAN (共享CPE) API BASE URL\n'
            'CU_SDWAN_BASE_URL="http://172.17.9.192:9213/enetxus/cu-sdwan/v2"\n'
            '# CTG API BASE URL（中国电信北向接口）\n'
            '# 9209 上该服务的实际网关前缀为 /enetxus/ccc/v2（与 CTG yaml 的 servers 一致）；\n'
            '# /enetxus/ctg/v2 在该环境返回 400 "No static resource"，需要切换时可通过环境变量 ENET_CTG_BASE_URL 覆盖。\n'
            'CTG_BASE_URL="http://172.17.9.192:9209/enetxus/ccc/v2"\n'
            '# 共享CPE测试：是否启用会真实编排 POP 节点的端到端正向用例（默认关闭，避免改动他人 POP 节点）\n'
            'SHAREBOX_E2E_ENABLED=True\n'
            '# 正向用例使用的网关设备 ID（需为环境内真实可达的应用/POP）\n'
            'SHAREBOX_GW_DEV_ID="172.17.12.26"\n'
        ),
    },
    "config.py.qa": {
        "anchor": '# MGR API BASE URL\nMGR_BASE_URL="http://172.16.30.145:9205/enetxus/mgr/v2"\n',
        "add": (
            '# CU-SDWAN (共享CPE) API BASE URL\n'
            'CU_SDWAN_BASE_URL="http://172.16.30.145:9213/enetxus/cu-sdwan/v2"\n'
            '# CTG API BASE URL（中国电信北向接口）\n'
            '# 该服务实际网关前缀为 /enetxus/ccc/v2（与 CTG yaml 的 servers 一致）；\n'
            '# /enetxus/ctg/v2 返回 400 "No static resource"，需要切换时可通过环境变量 ENET_CTG_BASE_URL 覆盖。\n'
            'CTG_BASE_URL="http://172.16.30.145:9209/enetxus/ccc/v2"\n'
            '# 共享CPE测试：是否启用会真实编排 POP 节点的端到端正向用例（QA 无专用测试设备，默认关闭）\n'
            'SHAREBOX_E2E_ENABLED=False\n'
            '# 正向用例使用的网关设备 ID（需为环境内真实可达的应用/POP；无专用设备时留空）\n'
            'SHAREBOX_GW_DEV_ID=""\n'
        ),
    },
    "config.py.test": {
        "anchor": '# MGR API BASE URL\nMGR_BASE_URL="http://172.16.30.171:9205/enetxus/mgr/v2"\n',
        "add": (
            '# CU-SDWAN (共享CPE) API BASE URL\n'
            'CU_SDWAN_BASE_URL="http://172.16.30.171:9213/enetxus/cu-sdwan/v2"\n'
            '# CTG API BASE URL（中国电信北向接口）\n'
            '# 该服务实际网关前缀为 /enetxus/ccc/v2（与 CTG yaml 的 servers 一致）；\n'
            '# /enetxus/ctg/v2 返回 400 "No static resource"，需要切换时可通过环境变量 ENET_CTG_BASE_URL 覆盖。\n'
            'CTG_BASE_URL="http://172.16.30.171:9209/enetxus/ccc/v2"\n'
            '# 共享CPE测试：是否启用会真实编排 POP 节点的端到端正向用例（TEST 无专用测试设备，默认关闭）\n'
            'SHAREBOX_E2E_ENABLED=False\n'
            '# 正向用例使用的网关设备 ID（需为环境内真实可达的应用/POP；无专用设备时留空）\n'
            'SHAREBOX_GW_DEV_ID=""\n'
        ),
    },
}

base = r"D:\cbc\enet-v2-internal-supporting-tools\automate_test"
for fname, spec in BLOCKS.items():
    path = base + "\\" + fname
    with io.open(path, "r", encoding="utf-8") as f:
        content = f.read()
    anchor = spec["anchor"]
    add = spec["add"]
    if "CU_SDWAN_BASE_URL" in content:
        print(fname, "already has CU_SDWAN_BASE_URL, skip")
        continue
    cnt = content.count(anchor)
    if cnt != 1:
        print(fname, "ANCHOR COUNT =", cnt, "ABORT")
        sys.exit(1)
    content = content.replace(anchor, anchor + add, 1)
    with io.open(path, "w", encoding="utf-8", newline="") as f:
        f.write(content)
    print(fname, "patched OK")
