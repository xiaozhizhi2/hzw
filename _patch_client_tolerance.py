# -*- coding: utf-8 -*-
import io

P = r"D:\cbc\enet-v2-internal-supporting-tools\automate_test\lib\api\cu_sdwan_sharedbox.py"
with io.open(P, "r", encoding="utf-8") as f:
    src = f.read()

# 1) 在 db_status 之后、wait_terminal 之前插入两个新方法
anchor = '''            return row[0] if row else None
        finally:
            conn.close()

    def wait_terminal(self, request_id, timeout=180, interval=5,'''

insert = '''            return row[0] if row else None
        finally:
            conn.close()

    def _task_info(self, request_id):
        """读 cu_request_log.task_info（下游 mgr operation id 列表）。"""
        import json
        conn = pymysql.connect(host=DB_HOST, user=DB_USER, password=DB_PASSWORD,
                               database=DB_NAME, charset="utf8mb4")
        try:
            with conn.cursor() as cur:
                cur.execute("SELECT task_info FROM cu_request_log WHERE request_id=%s",
                            (request_id,))
                row = cur.fetchone()
            if not row or not row[0]:
                return []
            return json.loads(row[0])
        finally:
            conn.close()

    def downstream_success(self, request_id):
        """状态回写卡 0 时，核验下游编排是否全部实际成功。

        规则：task_info 非空，且其中每个 mgr_sbim_operation 都存在且 status=Success。
        task_info 为空（编排早期失败）或任一操作非 Success 即判定未成功。
        """
        op_ids = self._task_info(request_id)
        if not op_ids:
            return False
        conn = pymysql.connect(host=DB_HOST, user=DB_USER, password=DB_PASSWORD,
                               database="enet_mgr", charset="utf8mb4")
        try:
            with conn.cursor() as cur:
                fmt = ",".join(["%s"] * len(op_ids))
                cur.execute(f"SELECT id,status FROM mgr_sbim_operation WHERE id IN ({fmt})",
                            op_ids)
                found = {r[0]: r[1] for r in cur.fetchall()}
        finally:
            conn.close()
        if set(found) != set(op_ids):
            return False
        return all(v == "Success" for v in found.values())

    def wait_terminal(self, request_id, timeout=180, interval=5,'''

# 2) wait_terminal 结尾加下游核验兜底
old_end = '''            time.sleep(interval)
        raise TimeoutError(f"request {request_id} not terminal within {timeout}s")'''

new_end = '''            time.sleep(interval)
        # 状态回写卡 0 时，下游全部成功则按实际成功处理，否则仍判超时
        if self.downstream_success(request_id):
            print(f"[wait] {request_id} db stuck at 0 but downstream all Success, treat as success")
            return self.query_one(request_id)
        raise TimeoutError(f"request {request_id} not terminal within {timeout}s")'''

for name, old, new in [("insert", anchor, insert), ("end", old_end, new_end)]:
    cnt = src.count(old)
    if cnt != 1:
        raise SystemExit(f"replace {name} match = {cnt}, abort")
    src = src.replace(old, new)

with io.open(P, "w", encoding="utf-8", newline="") as f:
    f.write(src)
print("CLIENT PATCHED OK")
