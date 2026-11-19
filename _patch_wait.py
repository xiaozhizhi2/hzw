# -*- coding: utf-8
import io
p=r'D:\cbc\enet-v2-internal-supporting-tools\automate_test\tests\api\test_sharedbox.py'
s=io.open(p,encoding='utf-8').read()

# 1) add helper + call at end of ensure_nac_policy
old_tail='''    _cur.execute("UPDATE mgr_cm_node_biz_object SET created_by='', updated_by='' WHERE id=%s",
                 (new_id,))
    _conn.commit()
    _conn.close()
'''
new_tail='''    _cur.execute("UPDATE mgr_cm_node_biz_object SET created_by='', updated_by='' WHERE id=%s",
                 (new_id,))
    _conn.commit()
    _conn.close()
    wait_synchronized(node_id)


def wait_synchronized(node_id, timeout=240):
    """等节点回到 Synchronized，避免配置变更仍在同步时后续 PUT 被拒。"""
    import time
    end = time.time() + timeout
    while time.time() < end:
        d = requests.get(f"{MGR_BASE}/nodes/{node_id}", headers=MGR_HEADERS, timeout=20).json()
        if d.get("syncState") == "Synchronized":
            return
        time.sleep(5)
'''
assert old_tail in s
s=s.replace(old_tail,new_tail)

# 2) wait before subnet step in E2E
old_sub='''        assert client.wait_terminal(rid_band, timeout=120)["processID"] == PROCESS_SUCCESS

        # 4) Subnet 增量 / 全量'''
new_sub='''        assert client.wait_terminal(rid_band, timeout=120)["processID"] == PROCESS_SUCCESS
        wait_synchronized(CPE01_NODE)

        # 4) Subnet 增量 / 全量'''
assert old_sub in s
s=s.replace(old_sub,new_sub)
io.open(p,'w',encoding='utf-8',newline='').write(s)
print('patched')
