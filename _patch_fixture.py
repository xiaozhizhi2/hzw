# -*- coding: utf-8 -*-
import io

P = r"D:\cbc\enet-v2-internal-supporting-tools\automate_test\tests\api\test_sharedbox.py"
with io.open(P, "r", encoding="utf-8") as f:
    src = f.read()

# ---- 替换 1：_mgr_del 增强 + 重试 + _clean_mgr 用 retry ----
old1 = '''def _mgr_del(path):
    return requests.delete(f"{MGR_BASE}/{path}", headers=MGR_HEADERS, timeout=60).status_code


def _clean_mgr():
    """mgr 侧按依赖顺序删除：binding→shaper→route→smartpath(policy/path)→vlan 子接口。"""
    for item in _CLEAN_NODES:
        B = f"config/nodes/{item['node']}"
        for b in _safe(_mgr_rows, f"{B}/qos/shaper-policies/bindings") or []:
            _safe(_mgr_del, f"{B}/qos/shaper-policies/bindings/{b['id']}")
        for s in _safe(_mgr_rows, f"{B}/qos/shaper-policies") or []:
            _safe(_mgr_del, f"{B}/qos/shaper-policies/{s['id']}")
        for r in _safe(_mgr_rows, f"{B}/routes") or []:
            _safe(_mgr_del, f"{B}/routes/{r['id']}")
        for p in _safe(_mgr_rows, f"{B}/enet-smartpaths/policies") or []:
            _safe(_mgr_del, f"{B}/enet-smartpaths/policies/{p['id']}")
        for p in _safe(_mgr_rows, f"{B}/enet-smartpaths/paths") or []:
            _safe(_mgr_del, f"{B}/enet-smartpaths/paths/{p['id']}")
        # 只删 vlan 子接口，基口（vlan=None）保留
        for e in _safe(_mgr_rows, f"{B}/interfaces/ethernets") or []:
            if e.get("vlan"):
                _safe(_mgr_del, f"{B}/interfaces/ethernets/{e['id']}")
'''

new1 = '''def _mgr_del(path):
    r = requests.delete(f"{MGR_BASE}/{path}", headers=MGR_HEADERS, timeout=60)
    if r.status_code not in (200, 204):
        raise requests.HTTPError(f"DELETE {r.status_code} {path}")
    return r.status_code


def _mgr_del_retry(path, retries=3, wait=5):
    """删除带重试：节点同步中或环境抖动时给 DELETE 多次机会。"""
    import time
    for i in range(retries):
        try:
            return _mgr_del(path)
        except Exception as exc:
            if i == retries - 1:
                raise
            print("[cleanup] retry delete:", str(exc)[:70])
            time.sleep(wait)


def _clean_mgr():
    """mgr 侧按依赖顺序删除：binding→shaper→route→smartpath(policy/path)→vlan 子接口。"""
    for item in _CLEAN_NODES:
        B = f"config/nodes/{item['node']}"
        for b in _safe(_mgr_rows, f"{B}/qos/shaper-policies/bindings") or []:
            _safe(_mgr_del_retry, f"{B}/qos/shaper-policies/bindings/{b['id']}")
        for s in _safe(_mgr_rows, f"{B}/qos/shaper-policies") or []:
            _safe(_mgr_del_retry, f"{B}/qos/shaper-policies/{s['id']}")
        for r in _safe(_mgr_rows, f"{B}/routes") or []:
            _safe(_mgr_del_retry, f"{B}/routes/{r['id']}")
        for p in _safe(_mgr_rows, f"{B}/enet-smartpaths/policies") or []:
            _safe(_mgr_del_retry, f"{B}/enet-smartpaths/policies/{p['id']}")
        for p in _safe(_mgr_rows, f"{B}/enet-smartpaths/paths") or []:
            _safe(_mgr_del_retry, f"{B}/enet-smartpaths/paths/{p['id']}")
        # 只删 vlan 子接口，基口（vlan=None）保留
        for e in _safe(_mgr_rows, f"{B}/interfaces/ethernets") or []:
            if e.get("vlan"):
                _safe(_mgr_del_retry, f"{B}/interfaces/ethernets/{e['id']}")
'''

# ---- 替换 2：设备完成标记检测用 grep -a ----
old2 = 'out = _safe(_anchor_sh, sn, "grep CLEANUP_DONE /tmp/cg.out 2>/dev/null || echo NONE")'
new2 = 'out = _safe(_anchor_sh, sn, "grep -a CLEANUP_DONE /tmp/cg.out 2>/dev/null || echo NONE")'

# ---- 替换 3：_run_cleanup 先等同步、两轮清理 ----
old3 = '''def _run_cleanup():
    print("[cleanup] teardown start")
    _safe(_clean_mgr)
    _safe(_clean_device)
    _safe(_clean_cpe_vpn)
    _safe(_trigger_sync)
    for item in _CLEAN_NODES:
        _safe(wait_synchronized, item["node"], 240)
    print("[cleanup] teardown finished")
'''

new3 = '''def _run_cleanup():
    print("[cleanup] teardown start")
    # 先等业务异步编排收尾，避免节点同步中 DELETE 被拒
    for item in _CLEAN_NODES:
        _safe(wait_synchronized, item["node"], 240)
    _safe(_clean_mgr)          # 第一轮：删 mgr 残留
    _safe(_clean_device)       # 设备侧清理
    _safe(_clean_cpe_vpn)
    _safe(_trigger_sync)       # 让 mgr 对齐设备
    for item in _CLEAN_NODES:
        _safe(wait_synchronized, item["node"], 240)
    _safe(_clean_mgr)          # 第二轮：兜底删同步后仍残留的对象
    for item in _CLEAN_NODES:
        _safe(wait_synchronized, item["node"], 240)
    print("[cleanup] teardown finished")
'''

for name, old, new in [("1", old1, new1), ("2", old2, new2), ("3", old3, new3)]:
    cnt = src.count(old)
    if cnt != 1:
        raise SystemExit(f"replace {name} match count = {cnt}, abort")
    src = src.replace(old, new)

with io.open(P, "w", encoding="utf-8", newline="") as f:
    f.write(src)
print("PATCHED OK")
