"""自选行情面板。选中代码是表格、悬浮球和图表共用的状态。"""
from __future__ import annotations

from pathlib import Path

from PySide6.QtCore import QSignalBlocker, Qt, QTimer, QUrl, Signal
from PySide6.QtGui import QColor, QDesktopServices, QKeySequence, QShortcut
from PySide6.QtWidgets import (
    QAbstractItemView, QApplication, QDialog, QFrame, QHBoxLayout, QHeaderView, QLabel, QLineEdit,
    QMainWindow, QMenu, QPlainTextEdit, QPushButton, QTableWidget, QTableWidgetItem, QTabBar,
    QVBoxLayout, QWidget,
)

import data_api
from charts import GOLD, LINE, MUTED, NEUTRAL, MarketChart, change_color
from data_api import A_VOLUME, A_VOLUME_NAME, MarketVolume
from refresh import QUOTE_MS, MarketLoader
import ths_sync
from watchlist import Watchlist, supermind_codes

PERIODS = [("minute", "分时"), ("day", "日 K"), ("week", "周 K"), ("month", "月 K")]
QUICK = [("上证指数", "sh000001"), ("深证成指", "sz399001"),
         ("创业板指", "sz399006"), ("沪深300", "sh000300"), (A_VOLUME_NAME, A_VOLUME)]
METRICS = ("今开", "最高", "最低", "昨收")


def _label(text="", role="muted"):
    widget = QLabel(text)
    widget.setObjectName(role)
    widget.setTextFormat(Qt.TextFormat.PlainText)
    return widget


class MainPanel(QMainWindow):
    active_changed = Signal(object)  # 代码或 None
    watch_changed = Signal()  # 自选列表或任一市场报价变化
    quote_changed = Signal(object, object, bool)  # 代码、当前快照、是否未更新

    def __init__(self, watchlist: Watchlist):
        super().__init__()
        self.watchlist = watchlist
        self._rows: dict[str, int] = {}
        self._active: str | None = None
        self._quotes: dict[str, data_api.Snapshot] = {}
        self._stale: set[str] = set()
        self._started = False
        self._ths_mtime = 0.0
        self._ths_timer = QTimer(self)
        self._ths_timer.timeout.connect(lambda: self.sync_ths_local(auto=True))
        self.loader = MarketLoader(self)
        self.loader.quotes_ready.connect(self._on_batch)
        self.loader.chart_ready.connect(self._on_chart)
        self.setWindowTitle("自选行情")
        self.setMinimumSize(900, 560)
        self.resize(1080, 648)
        self._build_ui()
        self._rebuild_table()
        self.set_active(watchlist.codes[0] if watchlist.codes else None)

    def _build_ui(self) -> None:
        root = QWidget()
        self.setCentralWidget(root)
        layout = QVBoxLayout(root)
        layout.setContentsMargins(14, 12, 14, 10)
        layout.setSpacing(10)

        toolbar = QHBoxLayout()
        toolbar.setSpacing(8)
        self._search = QLineEdit()
        self._search.setPlaceholderText("输入代码添加，或输入自选名称定位")
        self._search.setToolTip("支持 600000、sh000001、kr005930、KOSPI、usNVDA、hfNQ、gdsAU9999")
        self._search.setClearButtonEnabled(True)
        self._search.returnPressed.connect(self._on_add)
        toolbar.addWidget(self._search, 1)
        add = QPushButton("添加")
        add.setObjectName("primary")
        add.clicked.connect(self._on_add)
        toolbar.addWidget(add)
        self._delete = QPushButton("移除")
        self._delete.clicked.connect(self._on_delete)
        toolbar.addWidget(self._delete)
        toolbar.addSpacing(10)
        for name, code in QUICK:
            button = QPushButton(name)
            if code == A_VOLUME:
                button.setToolTip("沪深 A 股成交量较上一交易日同期的变化，另显示实时成交额")
            button.clicked.connect(lambda _=False, c=code: self._add_direct(c))
            toolbar.addWidget(button)
        layout.addLayout(toolbar)

        body = QHBoxLayout()
        body.setSpacing(12)
        layout.addLayout(body, 1)
        left = QFrame()
        left.setObjectName("surface")
        left.setFixedWidth(432)
        watch = QVBoxLayout(left)
        watch.setContentsMargins(1, 1, 1, 1)
        watch.setSpacing(0)
        summary = QHBoxLayout()
        summary.setContentsMargins(13, 11, 13, 11)
        summary.setSpacing(6)
        self._count = _label("", "section")
        summary.addWidget(self._count)
        ths = QPushButton("导入同花顺")
        ths.setObjectName("refresh")
        ths.clicked.connect(self._open_supermind)
        summary.addWidget(ths)
        pc = QPushButton("PC同步")
        pc.setObjectName("refresh")
        pc.setToolTip("与同花顺PC客户端自选股合并去重，只增不减")
        pc.clicked.connect(self.sync_ths_local)
        summary.addWidget(pc)
        summary.addStretch()
        self._breadth = _label()
        summary.addWidget(self._breadth)
        watch.addLayout(summary)
        self._table = QTableWidget(0, 5)
        self._table.setHorizontalHeaderLabels(["名称", "代码", "现价", "涨跌", "涨跌幅"])
        self._table.verticalHeader().hide()
        self._table.verticalHeader().setDefaultSectionSize(36)
        self._table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self._table.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self._table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self._table.setShowGrid(False)
        self._table.setAlternatingRowColors(True)
        self._table.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self._table.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self._table.customContextMenuRequested.connect(self._on_table_menu)
        self._table.currentCellChanged.connect(self._on_row_changed)
        header = self._table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Fixed)
        self._table.setColumnWidth(1, 88)
        header.setMinimumSectionSize(61)
        for col in range(2, 5):
            header.setSectionResizeMode(col, QHeaderView.ResizeMode.ResizeToContents)
        for col in range(5):
            align = Qt.AlignmentFlag.AlignLeft if col < 2 else Qt.AlignmentFlag.AlignRight
            self._table.horizontalHeaderItem(col).setTextAlignment(align | Qt.AlignmentFlag.AlignVCenter)
        watch.addWidget(self._table)
        body.addWidget(left)

        right = QFrame()
        right.setObjectName("surface")
        detail = QVBoxLayout(right)
        detail.setContentsMargins(16, 13, 16, 8)
        detail.setSpacing(7)
        title = QHBoxLayout()
        self._name = _label("", "name")
        self._name.setMinimumWidth(0)
        self._code = _label()
        self._source_time = _label()
        title.addWidget(self._name)
        title.addWidget(self._code)
        title.addStretch()
        title.addWidget(self._source_time)
        detail.addLayout(title)
        prices = QHBoxLayout()
        self._price = _label("—", "price")
        self._change = _label("", "change")
        prices.addWidget(self._price)
        prices.addWidget(self._change)
        self._amount_delta = _label()
        prices.addWidget(self._amount_delta)
        prices.addStretch()
        detail.addLayout(prices)
        metrics = QHBoxLayout()
        self._metrics = []
        self._metric_titles = [_label(text) for text in METRICS]
        for title in self._metric_titles:
            metrics.addWidget(title)
            value = _label("—", "metric")
            self._metrics.append(value)
            metrics.addWidget(value)
            metrics.addStretch()
        detail.addLayout(metrics)
        detail.addSpacing(6)
        self._tabs = QTabBar()
        self._tabs.setExpanding(False)
        self._tabs.setDrawBase(False)
        for period, title in PERIODS:
            self._tabs.addTab(title)
        self._tabs.currentChanged.connect(self._select_chart)
        detail.addWidget(self._tabs)
        self._chart = MarketChart()
        detail.addWidget(self._chart, 1)
        body.addWidget(right, 1)

        footer = QHBoxLayout()
        self._connection = _label()
        self._status = _label()
        self._message_timer = QTimer(self)
        self._message_timer.setSingleShot(True)
        self._message_timer.timeout.connect(self._status.clear)
        footer.addWidget(self._connection)
        footer.addWidget(self._status)
        footer.addStretch()
        footer.addWidget(_label("Alt+F 展开自选    Alt+D 显隐    Alt+S 切换"))
        refresh = QPushButton("刷新  F5")
        refresh.setObjectName("refresh")
        refresh.clicked.connect(self.refresh)
        footer.addWidget(refresh)
        layout.addLayout(footer)
        QShortcut(QKeySequence("F5"), self, activated=self.refresh)
        QShortcut(QKeySequence("Ctrl+F"), self, activated=self._search.setFocus)
        delete = QShortcut(QKeySequence("Delete"), self._table, activated=self._on_delete)
        delete.setContext(Qt.ShortcutContext.WidgetShortcut)

    def update_status(self, text: str) -> None:
        self._status.setText(text)
        self._message_timer.start(3500)

    def _open_supermind(self):
        dialog = QDialog(self)
        dialog.setWindowTitle("从同花顺 SuperMind 导入自选")
        dialog.resize(520, 315)
        layout = QVBoxLayout(dialog)
        layout.addWidget(_label("在 SuperMind 的研究环境中运行查询代码，仅查询“我的自选”。", "metric"))
        actions = QHBoxLayout()
        copy = QPushButton("复制只读查询代码")
        visit = QPushButton("打开 SuperMind 官网")
        actions.addWidget(copy)
        actions.addWidget(visit)
        layout.addLayout(actions)
        result = QPlainTextEdit()
        result.setPlaceholderText("粘贴查询输出的 JSON，不要输入密码、验证码或密钥")
        layout.addWidget(result)
        preview = _label("导入前自动备份当前自选，不修改同花顺账号。")
        preview.setWordWrap(True)
        layout.addWidget(preview)
        apply = QPushButton("替换本地自选")
        apply.setEnabled(False)
        layout.addWidget(apply)

        def copy_query():
            script = Path(__file__).with_name("supermind_export.py")
            try:
                QApplication.clipboard().setText(script.read_text(encoding="utf-8"))
                copy.setText("已复制查询代码")
            except OSError:
                preview.setText("无法读取 supermind_export.py")

        def validate():
            try:
                codes = supermind_codes(result.toPlainText())
            except ValueError as exc:
                preview.setText(str(exc))
                apply.setEnabled(False)
                return
            preview.setText(f"共 {len(codes)} 只 · 将自动备份原自选。前几项为 " + "、".join(codes[:4]))
            apply.setEnabled(True)

        def import_result():
            try:
                self.import_supermind(result.toPlainText())
            except (OSError, ValueError) as exc:
                preview.setText(f"导入失败，原列表已保留。{exc}")
                return
            dialog.accept()

        copy.clicked.connect(copy_query)
        visit.clicked.connect(lambda: QDesktopServices.openUrl(QUrl("https://quant.10jqka.com.cn/")))
        result.textChanged.connect(validate)
        apply.clicked.connect(import_result)
        dialog.exec()
        dialog.deleteLater()

    def import_supermind(self, text: str):
        if not self.watchlist.import_supermind(text):
            self.update_status("与同花顺自选一致")
            return
        codes = self.watchlist.codes
        self._quotes = {c: self._quotes[c] for c in codes if c in self._quotes}
        self._stale.intersection_update(codes)
        self._rebuild_table()
        self.set_active(self._active if self._active in self._rows else codes[0])
        self.update_status(f"已导入同花顺自选 {len(codes) - codes.count(A_VOLUME)} 只")

    def sync_ths_local(self, auto: bool = False) -> None:
        """合并同花顺 PC 自选，保留本地标的和行情汇总项。"""
        try:
            result = ths_sync.sync(self.watchlist)
        except Exception as exc:
            if not auto:
                self.update_status(f"同步失败：{exc}")
            return
        self._ths_mtime = ths_sync.selfstock_mtime()
        if not result["changed"]:
            if not auto:
                self.update_status(f"已包含同花顺自选 {result['ths']} 只，本地共 {result['total']} 项")
            return
        codes = self.watchlist.codes
        self._quotes = {c: self._quotes[c] for c in codes if c in self._quotes}
        self._stale.intersection_update(codes)
        self._rebuild_table()
        self.set_active(self._active if self._active in self._rows else (codes[0] if codes else None))
        msg = f"已合并同花顺自选，新增 {result['added']} 只，共 {result['total']} 项"
        if result["skipped"]:
            msg += f"（{result['skipped']} 只板块指数跳过）"
        self.update_status(msg)

    def _on_add(self) -> None:
        text = self._search.text().strip()
        if not text:
            return
        code = data_api.normalize_code(text)
        if not code:
            matches = [c for c in self.watchlist.codes if c in self._quotes
                       and text.casefold() in self._quotes[c].name.casefold()]
            if not matches:
                self.update_status("未匹配自选名称，请输入带市场前缀的代码")
                return
            code = matches[0]
        self._add_direct(code)
        self._search.clear()

    def _add_direct(self, code: str) -> None:
        try:
            added = self.watchlist.add(code)
        except OSError:
            self.update_status("自选保存失败，请检查文件权限")
            return
        if added:
            self._rebuild_table()
        self.set_active(code)
        self.update_status(("已添加 " if added else "已定位 ") + (A_VOLUME_NAME if code == A_VOLUME else code))

    def _on_delete(self) -> None:
        if self._active:
            self._remove_code(self._active)

    def _remove_code(self, code: str) -> None:
        if code not in self._rows:
            return
        index = self._rows[code]
        try:
            self.watchlist.remove(code)
        except OSError:
            self.update_status("自选保存失败，请检查文件权限")
            return
        self._quotes.pop(code, None)
        self._stale.discard(code)
        self._rebuild_table()
        if code == self._active:
            codes = self.watchlist.codes
            self.set_active(codes[min(index, len(codes) - 1)] if codes else None)
        self.update_status(f"已移除 {A_VOLUME_NAME if code == A_VOLUME else code}")

    def _on_table_menu(self, pos) -> None:
        row = self._table.rowAt(pos.y())
        if row < 0:
            return
        code = self.watchlist.codes[row]
        menu = QMenu(self)
        remove = menu.addAction(f"移除 {A_VOLUME_NAME if code == A_VOLUME else code}")
        if menu.exec(self._table.viewport().mapToGlobal(pos)) is remove:
            self._remove_code(code)
        menu.deleteLater()

    def _rebuild_table(self) -> None:
        # 先按自选顺序建行，未拿到报价的标的也可选中或删除。
        self._rows = {c: i for i, c in enumerate(self.watchlist.codes)}
        with QSignalBlocker(self._table):
            self._table.clearSpans()
            self._table.setRowCount(0)
            self._table.setRowCount(len(self._rows))
            for code, row in self._rows.items():
                for col in range(5):
                    item = QTableWidgetItem()
                    align = Qt.AlignmentFlag.AlignLeft if col < 2 else Qt.AlignmentFlag.AlignRight
                    item.setTextAlignment(align | Qt.AlignmentFlag.AlignVCenter)
                    self._table.setItem(row, col, item)
                if code == A_VOLUME:
                    self._table.setSpan(row, 2, 1, 3)
                self._update_row(code)
            if self._active in self._rows:
                self._table.selectRow(self._rows[self._active])
        self._delete.setEnabled(bool(self._rows))
        self._count.setText(f"自选股   {len(self._rows)}")
        self._summary()
        self.watch_changed.emit()
        if self._started:
            self.loader.set_codes(self.watchlist.codes)

    def on_quotes(self, quotes: dict[str, data_api.Snapshot]) -> None:
        """处理一整轮自选快照。分市场轮询只更新其实际请求过的代码。"""
        self._on_batch(self.watchlist.codes, quotes)

    def _on_batch(self, codes, quotes) -> None:
        changed = set()
        for code in codes:
            if code not in self._rows:
                continue
            q = quotes.get(code)
            if q is None:
                if code in self._stale:
                    continue
                self._stale.add(code)
            else:
                if code not in self._stale and self._quotes.get(code) == q:
                    continue
                self._stale.discard(code)
                self._quotes[code] = q
            changed.add(code)
            self._update_row(code)
        if self._active in changed:
            self._update_active()
        self._summary()
        if changed:
            self.watch_changed.emit()

    def surrounding_quotes(self) -> dict[str, tuple[data_api.Snapshot | None, bool]]:
        """外围球直接复用当前自选行情，包含加载中和本轮未更新的标的。"""
        return {c: (self._quotes.get(c), c in self._stale)
                for c in self.watchlist.codes if c != self._active}

    def _update_row(self, code) -> None:
        row = self._rows[code]
        q = self._quotes.get(code)
        stale = code in self._stale
        if code == A_VOLUME:
            totals = f"{q.primary_text}    ·    {q.secondary_text}元" if q else "暂无数据" if stale else "加载中"
            values = [A_VOLUME_NAME, "沪深合计", totals, "", ""]
            tip = q.tooltip if q else "沪深 A 股累计成交量及成交额（不含北交所）"
        elif q:
            digits = data_api.decimals(code)
            values = [q.short_name, code, q.primary_text, f"{q.change:+.{digits}f}", q.secondary_text]
            tip = f"{q.name}   {q.timestamp}"
        else:
            values = ["暂无报价" if stale else "加载中", code, "—", "—", "—"]
            tip = code
        if stale:
            values[0] = "· " + values[0]
            tip += "\n本轮未更新，请检查代码或网络"
        for col, value in enumerate(values):
            item = self._table.item(row, col)
            if item.text() != value:
                item.setText(value)
            color = (GOLD if stale and col == 0 else MUTED if stale or col == 1 or not q
                     else LINE if code == A_VOLUME else NEUTRAL if col == 0 else change_color(q.change))
            item.setForeground(QColor(color))
            item.setToolTip(tip)

    def _summary(self):
        current = [q for c, q in self._quotes.items() if c not in self._stale]
        changes = [q.change for q in current if isinstance(q, data_api.Quote)]
        up = sum(change > .0005 for change in changes)
        down = sum(change < -.0005 for change in changes)
        self._breadth.setText(f"涨 {up}     平 {len(changes) - up - down}     跌 {down}")
        if not self._rows:
            text = "输入代码或点击指数添加自选"
        elif self._stale:
            text = f"{len(self._stale)} 只未更新，正在重试"
        elif len(current) < len(self._rows):
            text = f"正在获取行情   {len(current)} / {len(self._rows)}"
        else:
            text = f"已刷新  {data_api.now_str()}    每 {QUOTE_MS // 1000} 秒轮询"
        self._connection.setText(self.watchlist.error or text)
        warn = self._stale or self.watchlist.error
        self._connection.setStyleSheet(f"color: {GOLD if warn else MUTED}")

    def _on_row_changed(self, row, *_):
        if 0 <= row < len(self.watchlist.codes):
            self.set_active(self.watchlist.codes[row])

    def set_active(self, code: str | None) -> None:
        if code is not None and code not in self._rows:
            return
        changed = code != self._active
        self._active = code
        if code:
            row = self._rows[code]
            with QSignalBlocker(self._table):
                self._table.selectRow(row)
                self._table.scrollToItem(self._table.item(row, 0))
        self._update_active()
        if changed:
            self.active_changed.emit(code)
        # 当前期货源只有日 K，现货只有报价。
        self._tabs.setEnabled(bool(code and not code.startswith("gds")))
        with QSignalBlocker(self._tabs):
            for i, (_, title) in enumerate(PERIODS):
                self._tabs.setTabText(i, ("分时", "日量", "周量", "月量")[i] if code == A_VOLUME else title)
            futures = bool(code and code.startswith("hf"))
            if futures and self._tabs.currentIndex() > 1:
                self._tabs.setCurrentIndex(1)
            for i in (2, 3):
                self._tabs.setTabEnabled(i, not futures)
        self._select_chart()

    def _update_active(self):
        code = self._active
        q = self._quotes.get(code)
        stale = code in self._stale
        self.quote_changed.emit(code, q, stale)
        volume = code == A_VOLUME
        name = A_VOLUME_NAME if volume else q.name if q else "等待报价" if code else "暂无自选"
        self._name.setText(self._name.fontMetrics().elidedText(name, Qt.TextElideMode.ElideRight, 188))
        self._name.setToolTip(name)
        self._code.setText("沪深 · 较上日同期" if volume else code or "")
        self._code.setToolTip("上证 A 股指数 + 深证 A 股指数，不含北交所" if volume else "")
        stamp = q.timestamp if q else ""
        night = isinstance(q, data_api.Quote) and q.overnight
        prefix = "未更新  " if stale else "夜盘  " if night else ""
        self._source_time.setText(prefix + stamp)
        self._source_time.setToolTip("行情源时间，各市场时区可能不同")
        self._source_time.setStyleSheet(f"color: {GOLD if prefix else MUTED}")
        self._price.setText(q.primary_text if q else "—")
        self._price.setToolTip(q.tooltip if isinstance(q, MarketVolume) else "")
        titles = ("沪市", "", "深市", "") if volume else METRICS
        values = ["—"] * 4
        change, color, delta = "", MUTED, None
        if isinstance(q, MarketVolume):
            change = f"成交额  {q.secondary_text}元"
            color = LINE
            delta = q.trend.amount_delta if q.trend else None
            values = [v for part in (q.sh, q.sz)
                      for v in (data_api.format_lots(part.volume), data_api.format_amount(part.amount) + "元")]
        elif q:
            n = data_api.decimals(code)
            change = f"{q.change:+.{n}f}    {q.secondary_text}"
            color = change_color(q.change)
            values = [f"{v:.{n}f}" if v > 0 else "—" for v in (q.open, q.high, q.low, q.prev_close)]
        self._change.setText(change)
        self._change.setStyleSheet(f"color:{MUTED if stale else color}")
        if isinstance(q, MarketVolume) and q.volume_change is not None:
            color = change_color(q.volume_change)
        self._price.setStyleSheet(f"color:{MUTED if stale else color}")
        self._amount_delta.setVisible(delta is not None)
        if delta is not None:
            self._amount_delta.setText(f"同期 {delta:+.1f}亿")
            self._amount_delta.setStyleSheet(f"color:{MUTED if stale else change_color(delta)}")
        for title, text, label, value in zip(self._metric_titles, titles, self._metrics, values):
            title.setText(text)
            title.setVisible(bool(text))
            label.setText(value)

    def cycle_active(self, delta: int) -> None:
        codes = self.watchlist.codes
        if codes:
            self.set_active(codes[(self._rows.get(self._active, -1) + delta) % len(codes)])

    def _select_chart(self) -> None:
        code = self._active or ""
        period = PERIODS[max(0, self._tabs.currentIndex())][0]
        supported = code and not code.startswith("gds")
        if not supported:
            message = "此品种仅提供报价" if code else "添加自选后查看行情"
            self._chart.reset(code, period, message)
        elif self._chart.key != (code, period):
            self._chart.reset(code, period)
        visible = self._started and self.isVisible() and not self.isMinimized()
        self.loader.set_target((code, period) if supported and visible else None)

    def _on_chart(self, key, result) -> None:
        if key != self._chart.key:
            return
        if result is None:
            self._chart.show_error("图表加载失败，按 F5 重试")
        else:
            self._chart.set_data(*result)

    def refresh(self) -> None:
        self.loader.refresh_quotes()
        self.loader.refresh_chart()
        self.update_status("已请求刷新")

    def start(self) -> None:
        self._started = True
        self.loader.set_codes(self.watchlist.codes)
        self._update_active()
        self._select_chart()
        self._ths_mtime = ths_sync.selfstock_mtime()
        self._ths_timer.start(20000)  # 每20秒检测同花顺自选文件变化

    def shutdown(self) -> None:
        self._started = False
        self._ths_timer.stop()
        self.loader.shutdown()

    def showEvent(self, event):
        super().showEvent(event)
        self._select_chart()

    def hideEvent(self, event):
        self.loader.set_target(None)
        super().hideEvent(event)

    def closeEvent(self, event):
        event.ignore()
        self.hide()
