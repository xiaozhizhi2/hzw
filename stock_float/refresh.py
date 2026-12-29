"""由 Qt 主线程调度刷新。工作线程只接收代码快照，不读取或修改界面。"""
from __future__ import annotations

from functools import partial
import logging

from PySide6.QtCore import QObject, QThreadPool, QTimer, Signal, Slot

import data_api

QUOTE_MS = 4000
CHART_MS = 30000


def _feed(code: str) -> str:
    if code.startswith("kr"):
        return "kr_stock" if code[2:].isdigit() else "kr_index"
    if code.startswith("us"):
        return "us"
    if code.startswith(("hf", "gds")):
        return "ext"
    return "cn"


class MarketLoader(QObject):
    """每个行情源至多一个在途请求，图表只跟踪可见标签。"""

    quotes_ready = Signal(object, object)  # 本批请求代码，成功报价
    chart_ready = Signal(object, object)   # (代码, 周期)，(日期, 数据) 或 None
    _batch_done = Signal(str, object, object)
    _chart_done = Signal(object, object)

    def __init__(self, parent=None):
        super().__init__(parent)
        self._pool = QThreadPool(self)
        self._pool.setMaxThreadCount(7)  # 五类报价 + 最多两个图表请求
        self._groups: dict[str, list[str]] = {}
        self._busy: set[str] = set()
        self._target: tuple[str, str] | None = None
        self._loading: set[tuple[str, str]] = set()
        self._queued = False
        self._closed = False
        self._batch_done.connect(self._receive_quotes)
        self._chart_done.connect(self._receive_chart)

        self._poll = QTimer(self)
        self._poll.setInterval(QUOTE_MS)
        self._poll.timeout.connect(self.refresh_quotes)
        self._periodic = QTimer(self)
        self._periodic.setInterval(CHART_MS)
        self._periodic.timeout.connect(self.refresh_chart)
        self._debounce = QTimer(self)
        self._debounce.setSingleShot(True)
        self._debounce.setInterval(120)
        self._debounce.timeout.connect(self.refresh_chart)

    def set_codes(self, codes: list[str]) -> None:
        groups: dict[str, list[str]] = {}
        for code in codes:
            groups.setdefault(_feed(code), []).append(code)
        changed = [key for key, group in groups.items() if group != self._groups.get(key)]
        self._groups = groups
        if not groups:
            self._poll.stop()
        elif not self._poll.isActive():
            self._poll.start()
        for key in changed:
            self._start_batch(key)

    def refresh_quotes(self) -> None:
        for key in self._groups:
            self._start_batch(key)

    def _start_batch(self, key: str) -> None:
        if self._closed or key in self._busy:
            return
        self._busy.add(key)
        self._pool.start(partial(self._fetch_quotes, key, self._groups[key]))

    def _fetch_quotes(self, key, codes):
        try:
            quotes = data_api.fetch_quotes(codes, retries=1)
        except Exception:
            logging.exception("行情请求失败 %s", key)
            quotes = {}
        self._batch_done.emit(key, codes, quotes)

    @Slot(str, object, object)
    def _receive_quotes(self, key, codes, quotes):
        self._busy.discard(key)
        if self._closed or key not in self._groups:
            return
        self.quotes_ready.emit(codes, quotes)
        if self._groups.get(key) != codes and key in self._groups:
            self._start_batch(key)

    def set_target(self, target: tuple[str, str] | None) -> None:
        self._target = target
        self._queued = False
        self._debounce.stop()
        self._periodic.stop()
        if target:
            self._debounce.start()
            self._periodic.start()

    def refresh_chart(self) -> None:
        self._debounce.stop()
        key = self._target
        if self._closed or not key or key in self._loading:
            return
        self._queued = len(self._loading) >= 2
        if self._queued:
            return
        self._loading.add(key)
        self._pool.start(partial(self._fetch_chart, key))

    def _fetch_chart(self, key):
        code, period = key
        try:
            result = (data_api.fetch_minute(code) if period == "minute"
                      else ("", data_api.fetch_kline(code, period, 160)))
        except Exception as exc:
            logging.warning("图表请求失败 %s %s: %s", code, period, exc)
            result = None
        self._chart_done.emit(key, result)

    @Slot(object, object)
    def _receive_chart(self, key, result):
        self._loading.discard(key)
        if self._closed:
            return
        if key == self._target:
            self.chart_ready.emit(key, result)
        elif self._queued:
            # 连续切换时若之前两个工作线程都忙，空闲后只补最后一次选择。
            self.refresh_chart()

    def shutdown(self) -> None:
        self._closed = True
        self._poll.stop()
        self.set_target(None)
        self._pool.clear()
        self._pool.waitForDone()
