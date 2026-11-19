# -*- coding: utf-8 -*-
"""CU-SDWAN 共享 CPE（sharedbox）接口客户端。

接口规范见《天维共享CPE配置接口规范-通道》。注意：
- 4.1 开通/关闭/更新/结果查询走信封（Request/PubInfo），响应为 Response(ErrorInfo/RetInfo)。
- 4.2 业务/套餐同步走 REST（无 BusiCode），响应为 code/msg/requestId/data。
- 直连服务无 token，使用 Permissionarn / OrganizationId 头。
- 真实 context path 为 /enetxus/cu-sdwan/v2，端点为 sharedbox/*（非 docx 写的 /sdwan 逻辑路径）。
"""
import datetime
import time

import pymysql
import requests

import config

# ---- 数据库（cu_request_log 权威状态；result_query 会把 WAITING 误报为成功）----
DB_HOST = "172.17.9.193"
DB_USER = "root"
DB_PASSWORD = "Oracle@2018"
DB_NAME = "enet_cu_sdwan"

# ---- 真实 processID 枚举（已实证；docx 文档写的 0/1/2 与实现不符）----
PROCESS_WAITING = 0    # 待处理
PROCESS_SUCCESS = 1    # 已完成并成功
PROCESS_PENDING = 2    # 排队/挂起（处理中）
PROCESS_FAILED = 3     # 已完成并失败（description 记失败原因）
PROCESS_TRANSIENT = 4  # 处理过程中的瞬时态
TERMINAL_STATUSES = (PROCESS_SUCCESS, PROCESS_FAILED)
IN_PROGRESS_STATUSES = (PROCESS_WAITING, PROCESS_PENDING, PROCESS_TRANSIENT)

# ---- 4.1 BusiCode ----
BUSI_ADD = "IO_AddShareBOXRes"
BUSI_DELETE = "IO_DelShareBOXRes"
BUSI_UPDATE_BAND = "IO_UpdateShareBOXBand"
BUSI_UPDATE_SUBNET = "IO_UpdateShareBOXSubnet"
BUSI_QUERY = "IO_QueryShareBOXResult"

DIRECT_HEADERS = {
    "Permissionarn": '[{"region":"*","accountId":"*","isName":true,"resource":"*"}]',
    "OrganizationId": "*",
    "Content-Type": "application/json",
}


class SharedBoxError(Exception):
    """共享 CPE 接口业务异常。"""


class SharedBoxClient:
    def __init__(self, base_url=None, timeout=30):
        self.base_url = (base_url or config.CU_SDWAN_BASE_URL).rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update(DIRECT_HEADERS)

    # ---------------- 信封构造 ----------------
    @staticmethod
    def build_envelope(busi_code, busi_params):
        now = datetime.datetime.now()
        stamp = now.strftime("%Y%m%d%H%M%S")
        return {
            "Request": {"BusiCode": busi_code, "BusiParams": busi_params},
            "PubInfo": {
                "TransactionId": "AX" + stamp,
                "ClientSysID": "SDWAN",
                "TransactionTime": now.strftime("%Y%m%d %H%M%S"),
            },
        }

    @staticmethod
    def parse_envelope(resp):
        """返回 (ErrorInfo, RetList)。"""
        data = resp.json()
        response = data["Response"]
        error_info = response["ErrorInfo"]
        ret_info = response.get("RetInfo") or {}
        return error_info, ret_info.get("RetList", [])

    def _post_envelope(self, path, busi_code, busi_params):
        body = self.build_envelope(busi_code, busi_params)
        return self.session.post(f"{self.base_url}/{path}", json=body, timeout=self.timeout)

    # ---------------- 4.1 业务接口 ----------------
    def add(self, box_list):
        return self._post_envelope("sharedbox/add", BUSI_ADD, {"BOXResList": box_list})

    def delete(self, box_list):
        return self._post_envelope("sharedbox/delete", BUSI_DELETE, {"BOXResList": box_list})

    def update_band(self, box_list):
        return self._post_envelope("sharedbox/update", BUSI_UPDATE_BAND, {"BOXResList": box_list})

    def update_subnet(self, box_list):
        return self._post_envelope("sharedbox/update", BUSI_UPDATE_SUBNET, {"BOXResList": box_list})

    def result_query(self, request_ids):
        return self._post_envelope("sharedbox/resultquery", BUSI_QUERY, {"RequestIds": request_ids})

    # ---------------- 4.2 同步接口（REST） ----------------
    def syn_service(self, payload, full=False):
        method = "PUT" if full else "PATCH"
        return self.session.request(method, f"{self.base_url}/sharedbox/synservice",
                                    json=payload, timeout=self.timeout)

    def syn_plan(self, payload, full=False):
        method = "PUT" if full else "PATCH"
        return self.session.request(method, f"{self.base_url}/sharedbox/synPlan",
                                    json=payload, timeout=self.timeout)

    # ---------------- 异步任务推进 ----------------
    def run_job(self, timeout=120):
        """手动触发 xxl-job 处理 WAITING 请求（确定性推进异步）。"""
        return self.session.post(f"{self.base_url}/internal/job/share-box/logs",
                                 json={}, timeout=timeout)

    def query_one(self, request_id):
        resp = self.result_query([request_id])
        _, ret_list = self.parse_envelope(resp)
        for item in ret_list:
            if item["RequestID"] == request_id:
                return item
        return None

    def db_status(self, request_id):
        """cu_request_log.status 权威状态（0 待处理/1 成功/3 失败/4 处理中）。"""
        conn = pymysql.connect(host=DB_HOST, user=DB_USER, password=DB_PASSWORD,
                               database=DB_NAME, charset="utf8mb4")
        try:
            with conn.cursor() as cur:
                cur.execute("SELECT status FROM cu_request_log WHERE request_id=%s",
                            (request_id,))
                row = cur.fetchone()
            return row[0] if row else None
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

    def wait_terminal(self, request_id, timeout=180, interval=5,
                      trigger_job=True, job_interval=30):
        """轮询直到真实终态（成功/失败）。

        result_query 会把 WAITING(0) 误报为成功(1)，故以 cu_request_log.status
        为权威：仅 db 状态为 1/3 才结束；处理中（0/2/4）继续轮询并稀疏触发 job。
        返回值仍为 result_query 的 item（含 resCode/resmsg）。
        """
        deadline = time.time() + timeout
        last_job = 0.0
        while time.time() < deadline:
            real = self.db_status(request_id)
            if real in TERMINAL_STATUSES:
                return self.query_one(request_id)
            item = self.query_one(request_id)
            status = item["processID"] if item else None
            if trigger_job and (real == PROCESS_WAITING or status in (PROCESS_WAITING, None)):
                now = time.time()
                if now - last_job >= job_interval:
                    try:
                        self.run_job(timeout=min(timeout, 120))
                    except requests.exceptions.RequestException:
                        pass
                    last_job = now
            time.sleep(interval)
        # 状态回写卡 0 时，下游全部成功则按实际成功处理，否则仍判超时
        if self.downstream_success(request_id):
            print(f"[wait] {request_id} db stuck at 0 but downstream all Success, treat as success")
            return self.query_one(request_id)
        raise TimeoutError(f"request {request_id} not terminal within {timeout}s")
