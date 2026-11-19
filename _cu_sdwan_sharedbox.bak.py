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

import requests

import config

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

    def wait_terminal(self, request_id, timeout=180, interval=5,
                      trigger_job=True, job_interval=30):
        """轮询直到终态（成功/失败）。

        避免并发 commission：job 只在请求仍处于 WAITING(0) 时稀疏触发
        （首次立即触发，之后至少间隔 job_interval）；一旦进入 PENDING(2)/
        TRANSIENT(4) 说明已在处理，仅查询不再触发。
        """
        deadline = time.time() + timeout
        last_job = 0.0
        while time.time() < deadline:
            item = self.query_one(request_id)
            status = item["processID"] if item else None
            if status in TERMINAL_STATUSES:
                return item
            if trigger_job and (status in (PROCESS_WAITING, None)):
                now = time.time()
                if now - last_job >= job_interval:
                    try:
                        self.run_job(timeout=min(timeout, 120))
                    except requests.exceptions.RequestException:
                        pass
                    last_job = time.time()
            time.sleep(interval)
        raise TimeoutError(f"request {request_id} not terminal within {timeout}s")
