"""由 Qt 主线程调度刷新。工作线程只接收代码快照，不读取或修改界面。"""
from __future__ import annotations

from dataclasses import replace
from functools import partial
import logging
import time

from PySide6.QtCore import QObject, QThreadPool, QTimer, Signal, Slot

import data_api

QUOTE_MS = 4000
CHART_MS = 30000
VOLUME_CHART = (data_api.A_VOLUME, "minute")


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
    _trend_done = Signal(object, object)

    def __init__(self, parent=None):
        super().__init__(parent)
        self._pool = QThreadPool(self)
        self._pool.setMaxThreadCount(8)  # 五类报价 + 同期成交量 + 最多两个图表请求
        self._groups: dict[str, list[str]] = {}
        self._busy: set[str] = set()
        self._target: tuple[str, str] | None = None
        self._loading: set[tuple[str, str]] = set()
        self._queued = False
        self._closed = False
        self._volume: data_api.MarketVolume | None = None
        self._trend_busy = False
        self._retry_at = 0.0
        self._batch_done.connect(self._receive_quotes)
        self._trend_done.connect(self._receive_trend)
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
        if data_api.A_VOLUME not in codes:
            self._volume = None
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
            if data_api.A_VOLUME in codes:
                quotes = data_api.fetch_quotes(codes, retries=1, include_trend=False)
            else:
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
        code = data_api.A_VOLUME
        if code in codes and code in self._groups[key]:
            volume = quotes.get(code)
            if isinstance(volume, data_api.MarketVolume):
                quotes[code] = self._attach_trend(volume)
            else:
                self._volume = None
        self.quotes_ready.emit(codes, quotes)
        if self._groups.get(key) != codes and key in self._groups:
            self._start_batch(key)

    def _attach_trend(self, volume: data_api.MarketVolume) -> data_api.MarketVolume:
        """历史分时单独加载，不拖慢整批实时行情。"""
        key = volume.trend_key
        trend = self._volume.trend if self._volume else None
        current = key and trend and trend.key == key
        if key and not current and not self._trend_busy and time.monotonic() >= self._retry_at:
            self._trend_busy = True
            self._pool.start(partial(self._fetch_trend, key))
        # 翻分钟时保留刚过去的读数，提示中始终标注其实际时点。
        if current or (key and trend and self._trend_busy and trend.date == key[0]
                       and _minutes(key[1]) - _minutes(trend.key[1]) == 1):
            volume = replace(volume, trend=trend)
        self._volume = volume
        return volume

    def _fetch_trend(self, key):
        try:
            trend = data_api.fetch_volume_trend(*key)
        except Exception as exc:
            logging.warning("同期成交量暂不可用 %s: %s", key, exc)
            trend = None
        self._trend_done.emit(key, trend)

    @Slot(object, object)
    def _receive_trend(self, key, trend):
        self._trend_busy = False
        if self._closed or not self._volume or self._volume.trend_key != key:
            return
        self._volume = replace(self._volume, trend=trend)
        self.quotes_ready.emit([data_api.A_VOLUME], {data_api.A_VOLUME: self._volume})
        if trend is None:
            self._retry_at = time.monotonic() + 15
        if self._target == VOLUME_CHART:
            self.refresh_chart()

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
        if self._closed or not key:
            return
        if key == VOLUME_CHART and self._volume is None and "cn" in self._busy:
            return
        if key == VOLUME_CHART and self._volume:
            trend = self._volume.trend
            if trend:
                self.chart_ready.emit(key, (trend.date, trend.rows))
                return
            if self._trend_busy:
                return
        if key in self._loading:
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
            if key != VOLUME_CHART or not self._volume or not self._volume.trend:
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


def _minutes(hhmm: str) -> int:
    return int(hhmm[:2]) * 60 + int(hhmm[2:])
