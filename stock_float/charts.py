"""分时与 K 线共用坐标和悬停交互。只在数据、尺寸或光标变化时绘制。"""
from __future__ import annotations

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QColor, QFont, QLinearGradient, QPainter, QPainterPath, QPen
from PySide6.QtWidgets import QWidget

from data_api import A_VOLUME, decimals, format_lots, volume_pct

UP = "#ff686b"
DOWN = "#32cf9a"
NEUTRAL = "#d3dbe7"
MUTED = "#8d9eb4"
GRID = "#283445"
LINE = "#61b6ff"
GOLD = "#f4bf62"
MA_COLORS = {5: GOLD, 10: LINE, 20: "#cd9af7"}
LEFT = Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter
RIGHT = Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter
CENTER = Qt.AlignmentFlag.AlignCenter


def change_color(value: float) -> str:
    return UP if value > 0.0005 else DOWN if value < -0.0005 else NEUTRAL


def _average(closes: list[float], window: int) -> list[float | None]:
    result = []
    total = 0
    for i, value in enumerate(closes):
        total += value
        if i >= window:
            total -= closes[i - window]
        result.append(total / window if i >= window - 1 else None)
    return result


def _volume(value: float) -> str:
    if value >= 1e8:
        return f"{value / 1e8:.2f}亿"
    if value >= 1e4:
        return f"{value / 1e4:.2f}万"
    return f"{value:,.0f}"


class MarketChart(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMouseTracking(True)
        self.setMinimumSize(360, 250)
        self._plot = QRectF()
        self._cursor: int | None = None
        self.reset("", "minute", "添加自选后查看行情")

    def reset(self, code: str, period: str, message: str = "正在加载…") -> None:
        self.key = (code, period)
        self._digits = decimals(code)
        self._minute = period == "minute"
        self._volume_only = code == A_VOLUME
        self._compare = self._volume_only and self._minute
        self._line_chart = self._minute or self._volume_only
        self._date = ""
        self.rows = []
        self._cursor = None
        self.message = message
        self.update()

    def set_data(self, date: str, rows: list) -> None:
        if not rows:
            self.show_error("暂无图表数据")
            return
        if rows == self.rows and self._date == date and not self.message:
            return
        self._date, self.rows = date or "", rows
        self.message = ""
        self._cursor = None
        if self._volume_only:
            lots = [r[1] for r in rows]
            self._lines = {"当日" if self._minute else "成交量": (lots, LINE)}
            low, high = 0, max(lots)
            if self._compare:
                prior = [r[2] if len(r) > 2 else None for r in rows]
                self._lines["上日同期"] = (prior, GOLD)
                high = max(high, max(v or 0 for v in prior))
        elif self._minute:
            self._lines = {"价格": ([r[1] for r in rows], LINE)}
            avg = [r[4] if r[4] > 0 else None for r in rows]
            if any(avg):
                self._lines["均价"] = (avg, GOLD)
            prices = [v for series, _ in self._lines.values() for v in series if v is not None]
            low, high = min(prices), max(prices)
        else:
            closes = [r[2] for r in rows]
            self._lines = {f"MA{n}": (_average(closes, n), color)
                           for n, color in MA_COLORS.items() if len(rows) >= n}
            low, high = min(r[4] for r in rows), max(r[3] for r in rows)
            self._max_volume = max(r[5] for r in rows)
        pad = max((high - low) * 0.08, 2 * 10 ** -self._digits)
        self._low = max(0.0, low - pad) if low >= 0 else low - pad
        self._high = high + pad
        self.update()

    def show_error(self, message: str) -> None:
        self.message = "刷新失败，保留上次图表" if self.rows else message
        self.update()

    def mouseMoveEvent(self, event):
        pos = event.position()
        index = None
        if self.rows and self._plot.contains(pos):
            x = (pos.x() - self._plot.left()) / self._plot.width()
            index = min(len(self.rows) - 1, int(x * len(self.rows)))
        if index != self._cursor:
            self._cursor = index
            self.update()

    def leaveEvent(self, event):
        self._cursor = None
        self.update()

    def paintEvent(self, event):
        with QPainter(self) as painter:
            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
            font = QFont("Microsoft YaHei UI")
            font.setPixelSize(12)
            painter.setFont(font)
            if not self.rows:
                painter.setPen(QColor(MUTED))
                painter.drawText(self.rect(), CENTER, self.message)
                return
            self._draw(painter)

    def _draw(self, p: QPainter) -> None:
        width, height = self.width(), self.height()
        def fmt(n):
            if self._volume_only:
                return format_lots(n)
            return f"{n:.{self._digits}f}"

        side = max(88 if self._volume_only else 51, p.fontMetrics().horizontalAdvance(fmt(self._high)) + 12)
        bottom = height - 31
        right = width - side
        top = 43 if self._line_chart and not self._compare else 65
        floor = bottom if self._line_chart else bottom - max(48, int(height * .2))
        self._plot = QRectF(10, top, right - 10, bottom - top)
        step = self._plot.width() / len(self.rows)

        def x(i):
            return 10 + (i + .5) * step

        def y(value):
            return floor - (floor - top) * (value - self._low) / (self._high - self._low)

        def label(rect, text, color=MUTED, align=LEFT):
            p.setPen(QColor(color))
            p.drawText(rect, align, text)

        def line(x1, y1, x2, y2, color=GRID, thickness=1):
            p.setPen(QPen(QColor(color), thickness))
            p.drawLine(QPointF(x1, y1), QPointF(x2, y2))

        # 坐标和网格。时间轴按有效交易点均匀分布，跳过午休。
        ticks = 4 if floor - top < 250 else 6
        for i in range(ticks + 1):
            value = self._high - i * (self._high - self._low) / ticks
            yy = y(value)
            line(10, yy, right, yy)
            label(QRectF(right + 4, yy - 10, side - 5, 20), fmt(value), align=RIGHT)
        intervals = min(len(self.rows) - 1, max(1, int(self._plot.width() / (83 if self._minute else 115))))
        for i in range(intervals + 1):
            j = round(i * (len(self.rows) - 1) / max(1, intervals))
            stamp = self.rows[j][0]
            text = stamp[:2] + ":" + stamp[2:] if self._minute else stamp
            tx = max(7, min(x(j) - 39, right - 78))
            label(QRectF(tx, bottom + 7, 78, 20), text, align=CENTER)

        if not self._line_chart:
            line(10, floor + 13, right, floor + 13)
            line(10, bottom, right, bottom)
            p.setRenderHint(QPainter.RenderHint.Antialiasing, False)
            body = max(1, step * .69)
            for i, (_, op, close, high, low, vol) in enumerate(self.rows):
                color = change_color(close - op)
                xx = x(i)
                line(xx, y(high), xx, y(low), color)
                p.fillRect(QRectF(xx - body / 2, min(y(op), y(close)), body,
                                  max(1, abs(y(op) - y(close)))), QColor(color))
                if self._max_volume > 0 and vol > 0:
                    bar = max(1, vol / self._max_volume * (bottom - floor - 19))
                    p.fillRect(QRectF(xx - body / 2, bottom - bar, body, bar), QColor(color))
            p.setRenderHint(QPainter.RenderHint.Antialiasing)

        for title, (values, color) in self._lines.items():
            path = QPainterPath()
            started = False
            for i, value in enumerate(values):
                if value is not None:
                    if not started:
                        path.moveTo(x(i), y(value))
                        started = True
                    else:
                        path.lineTo(x(i), y(value))
                else:
                    started = False
            filled = title == "价格" or (self._volume_only and title != "上日同期")
            if filled:
                area = QPainterPath(path)
                area.lineTo(x(len(values) - 1), floor)
                area.lineTo(x(0), floor)
                gradient = QLinearGradient(0, top, 0, floor)
                gradient.setColorAt(0, QColor(61, 158, 255, 60))
                gradient.setColorAt(1, QColor(61, 158, 255, 3))
                p.fillPath(area, gradient)
            style = Qt.PenStyle.DashLine if title == "上日同期" else Qt.PenStyle.SolidLine
            p.setPen(QPen(QColor(color), 1.7 if filled else 1.3, style))
            p.drawPath(path)

        # 固定的读数区避免工具提示遮住当前蜡烛。
        index = self._cursor if self._cursor is not None else len(self.rows) - 1
        row = self.rows[index]
        offset = 9
        if self._minute:
            day = self._date
            if len(day) == 8:
                day = f"{day[:4]}-{day[4:6]}-{day[6:]}"
            text = f"{day}  {row[0][:2]}:{row[0][2:]}"
            label(QRectF(offset, 2, 135, 22), text, NEUTRAL)
            offset += p.fontMetrics().horizontalAdvance(text) + 16
            if self._compare:
                pct = volume_pct(row[1], row[2] if len(row) > 2 else None)
                text = f"较上日同期 {pct:+.2f}%" if pct is not None else "暂无同期数据"
                label(QRectF(offset, 2, width - offset, 22), text,
                      change_color(pct) if pct is not None else MUTED)
                offset = 9
        elif self._volume_only:
            label(QRectF(offset, 2, 104, 22), row[0], NEUTRAL)
            offset += 104
        else:
            text = f"{row[0]}   开 {fmt(row[1])}   高 {fmt(row[3])}   低 {fmt(row[4])}   收 {fmt(row[2])}"
            label(QRectF(9, 2, width - 10, 22), text, NEUTRAL)
            label(QRectF(right + 3, floor + 14, side - 3, 40), f"成交量\n{_volume(row[5])}", align=RIGHT)

        for name, (values, color) in self._lines.items():
            if values[index] is not None:
                text = f"{name} {fmt(values[index])}"
                size = p.fontMetrics().horizontalAdvance(text)
                label(QRectF(offset, top - 40, size + 4, 22), text, color)
                offset += size + 16

        xx, yy = x(index), y(row[1 if self._line_chart else 2])
        if self._cursor is not None:
            p.setPen(QPen(QColor(MUTED), 1, Qt.PenStyle.DashLine))
            p.drawLine(QPointF(xx, top), QPointF(xx, bottom))
            p.drawLine(QPointF(10, yy), QPointF(right, yy))
        if self._line_chart or self._cursor is not None:
            p.setPen(QPen(QColor("#121c29"), 1.5))
            p.setBrush(QColor(LINE if self._line_chart else NEUTRAL))
            p.drawEllipse(QPointF(xx, yy), 4, 4)
        if self.message:
            notice = QRectF(13, top + 5, 167, 25)
            p.fillRect(notice, QColor("#392f22"))
            label(notice, self.message, GOLD, CENTER)
