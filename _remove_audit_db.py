# -*- coding: utf-8 -*-
import io
P = r"D:\cbc\enet-v2-internal-supporting-tools\automate_test\tests\api\test_sharedbox.py"
with io.open(P, "r", encoding="utf-8") as f:
    src = f.read()

# 1) 删除 _clear_audit_cols 整个函数（含其后两个空行）
a0 = '''def _clear_audit_cols(ids):
    """清空 mgr biz_object 审计列：GET 回读名称，白名单 PUT 要求 UUID，名称会被拒。"""
    ids = list(ids)
    if not ids:
        return
    import pymysql
    _conn = pymysql.connect(host="172.17.9.193", user="root",
                            password="Oracle@2018", database="enet_mgr", charset="utf8mb4")
    _cur = _conn.cursor()
    _cur.execute("UPDATE mgr_cm_node_biz_object SET created_by='', updated_by='' "
                  "WHERE id IN %s", (tuple(ids),))
    _conn.commit()
    _conn.close()


def ensure_nac_policy(node_id, vpn):'''
n0 = "def ensure_nac_policy(node_id, vpn):"

# 2) hit 分支去掉改库
a1 = '''    if hit:
        # 策略已存在也要清空审计列，否则白名单 PUT 因名称被拒
        _clear_audit_cols(pol["id"] for pol in hit)
        wait_synchronized(node_id)
        return'''
n1 = '''    if hit:
        wait_synchronized(node_id)
        return'''

# 3) 重建分支去掉改库
a2 = '''    new_id = r.json()["ids"][0]
    # mgr 回读 createdBy 为名称，白名单 PUT 校验非 UUID 而失败，清空审计列
    _clear_audit_cols([new_id])
    wait_synchronized(node_id)'''
n2 = '''    r.json()["ids"][0]
    wait_synchronized(node_id)'''

for name, old, new in [("fn", a0, n0), ("hit", a1, n1), ("rebuild", a2, n2)]:
    c = src.count(old)
    if c != 1:
        raise SystemExit(f"{name} match={c}, abort")
    src = src.replace(old, new)

with io.open(P, "w", encoding="utf-8", newline="") as f:
    f.write(src)
print("AUDIT DB REMOVED")
