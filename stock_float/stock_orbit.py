"""自选股环形展开层。所有外围球共用一个透明窗口和一次展开动画。"""
from __future__ import annotations

import math

from PySide6.QtCore import (
    QAbstractAnimation, QEasingCurve, QEvent, QPoint, QPointF, QRect, QRectF,
    Qt, QVariantAnimation, Signal,
)
from PySide6.QtGui import QColor, QFont, QGuiApplication, QPainter, QPen, QRegion
from PySide6.QtWidgets import QToolTip, QWidget

from charts import GOLD, LINE, MUTED, NEUTRAL, change_color
from data_api import A_VOLUME, A_VOLUME_NAME, MarketVolume
from float_ball import SIZE, FloatBall


def positions(center: QPoint, screen: QRect, count: int) -> tuple[int, list[QPoint]]:
    """返回外围球直径和屏幕坐标。优先单圈，靠边或数量较多时用多圈。"""
    if count <= 0:
        return 80, []

    def ring(radius, n, offset=0.0):
        for i in range(n):
            a = math.tau * (i + offset) / n
            yield center + QPoint(round(radius * math.sin(a)), -round(radius * math.cos(a)))

    for size in range(80, 15, -8):
        margin = size // 2 + 3
        bounds = screen.adjusted(margin, margin, -margin, -margin)
        step = size + max(6, size // 7)
        first = (SIZE + size) // 2 + 12
        if count <= 12:
            radius = max(first, math.ceil(step / (2 * math.sin(math.pi / max(2, count)))))
            points = list(ring(radius, count))
            if all(bounds.contains(p) for p in points):
                return size, points

        points = []
        radius = first
        while radius <= math.hypot(screen.width(), screen.height()):
            capacity = int(math.pi / math.asin(step / (2 * radius)))
            slots = [p for p in ring(radius, capacity) if bounds.contains(p)]
            left = count - len(points)
            if len(slots) >= left:
                # 最后一圈均匀分布，避免所有剩余球挤在同一侧。
                full = list(ring(radius, left))
                half = [p for p in ring(radius, 2 * left, .5) if bounds.contains(p)]
                if all(bounds.contains(p) for p in full):
                    points.extend(full)
                elif 2 * left <= capacity and len(half) == left:
                    points.extend(half)
                else:
                    points.extend(slots[int((i + .5) * len(slots) / left)] for i in range(left))
                return size, points
            points.extend(slots)
            radius += step
    return 0, []


class StockOrbit(QWidget):
    selected = Signal(str)

    def __init__(self, ball: FloatBall, provider):
        flags = (Qt.WindowType.Tool | Qt.WindowType.FramelessWindowHint
                 | Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.WindowDoesNotAcceptFocus)
        super().__init__(ball, flags)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating)
        self.setMouseTracking(True)
        self._ball = ball
        self._provider = provider
        self._quotes = {}
        self._codes: list[str] = []
        self._points: list[QPoint] = []
        self._hover = None
        self._pressed_code = None
        self._size = 80
        self._origin = QPoint()
        self._progress = 0.0
        self.expanded = False

        self._animation = QVariantAnimation(self)
        self._animation.setDuration(240)
        self._animation.setStartValue(0.0)
        self._animation.setEndValue(1.0)
        self._animation.setEasingCurve(QEasingCurve.Type.InOutCubic)
        self._animation.valueChanged.connect(self._set_progress)
        self._animation.finished.connect(self._finished)
        ball.installEventFilter(self)
        ball.spread_requested.connect(self.toggle)
        ball.appearance_changed.connect(self._apply_style)

    def _apply_style(self):
        self.setWindowOpacity(self._ball.windowOpacity())
        self.update()

    def toggle(self):
        if not self.expanded:
            if not self._ball.isVisible():
                self._ball.show()
            if not self._provider():
                QToolTip.showText(self._ball.geometry().center(), "添加至少两只自选后可展开", self._ball)
                return
            self.expanded = True
            self._apply_style()
            self.refresh()
            if not self.expanded:
                return
            self.show()
            self._animation.setDirection(QAbstractAnimation.Direction.Forward)
        else:
            self.expanded = False
            self._hover = None
            QToolTip.hideText()
            self._animation.setDirection(QAbstractAnimation.Direction.Backward)
        if self._animation.state() != QAbstractAnimation.State.Running:
            self._animation.start()

    def _reset(self):
        self._animation.stop()
        self.expanded = False
        self._hover = None
        self._pressed_code = None
        self.unsetCursor()
        self.setToolTip("")
        self._progress = 0.0
        self._codes.clear()
        self._quotes = {}
        self._points.clear()
        self.hide()

    def _finished(self):
        if not self.expanded:
            self._reset()

    def _set_progress(self, value):
        self._progress = value
        self.update()

    def eventFilter(self, obj, event):
        if obj is self._ball and self.isVisible():
            if event.type() == QEvent.Type.Hide:
                self._reset()
            elif event.type() == QEvent.Type.Move:
                self._layout()
        return super().eventFilter(obj, event)

    @staticmethod
    def _sorted_codes(quotes):
        """成交量固定在首位，证券按涨跌幅降序，无报价的排最后。"""
        def key(code):
            if code == A_VOLUME:
                return (-1, 0.0)
            quote, _stale = quotes[code]
            if quote is None:
                return (1, 0.0)
            return (0, -quote.change_pct)
        return sorted(quotes, key=key)

    def refresh(self):
        if not self.expanded:
            return
        quotes = self._provider()
        if not quotes:
            self._reset()
            return
        # 指针停留时只更新数字，避免按下与抬起之间标的换位。
        locked = (self._hover or self._pressed_code) and quotes.keys() == self._quotes.keys()
        ordered = self._codes if locked else self._sorted_codes(quotes)
        if ordered != self._codes:
            # 仅排名变化时重排位置，排名不变只更新数据，避免频繁跳动。
            self._codes = ordered
            self._hover = None
            self.unsetCursor()
            self.setToolTip("")
            self._layout()
            if not self.expanded:
                return
        self._quotes = quotes
        if self._hover:
            self._update_tooltip()
        self.update()

    def _layout(self):
        center = self._ball.geometry().center()
        screen = QGuiApplication.screenAt(center) or self._ball.screen()
        self._size, points = positions(center, screen.availableGeometry(), len(self._codes))
        if not points:
            self._reset()
            QToolTip.showText(center, "屏幕空间不足，请在面板中查看全部自选", self._ball)
            return
        bounds = QRect(center, center)
        for point in points:
            bounds = bounds.united(QRect(point, point))
        margin = self._size // 2 + 2
        bounds.adjust(-margin, -margin, margin, margin)
        self.setGeometry(bounds)
        self._origin = center - bounds.topLeft()
        self._points = [p - bounds.topLeft() for p in points]

    def _hit(self, pos):
        if self._progress < 1 or not self.expanded:
            return None
        for code, point in zip(self._codes, self._points):
            if math.hypot(pos.x() - point.x(), pos.y() - point.y()) <= self._size / 2:
                return code
        return None

    def mouseMoveEvent(self, event):
        code = self._hit(event.position())
        if code != self._hover:
            self._hover = code
            self.setCursor(Qt.CursorShape.PointingHandCursor if code else Qt.CursorShape.ArrowCursor)
            self._update_tooltip()
            self.update()

    def _update_tooltip(self):
        code = self._hover
        if not code:
            self.setToolTip("")
            return
        quote, stale = self._quotes[code]
        name = f"{quote.name}   {code}   {quote.timestamp}" if quote else code
        if isinstance(quote, MarketVolume):
            name = quote.tooltip
        self.setToolTip(name + ("   未更新" if stale else "") + "\n单击切换到中心")

    def leaveEvent(self, event):
        self._hover = None
        self.unsetCursor()
        self.setToolTip("")
        self.refresh()

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self._pressed_code = self._hit(event.position())
            self._hover = self._pressed_code

    def mouseReleaseEvent(self, event):
        code = self._hit(event.position())
        pressed, self._pressed_code = self._pressed_code, None
        if code and pressed == code and event.button() == Qt.MouseButton.LeftButton:
            QToolTip.hideText()
            self.selected.emit(code)

    def wheelEvent(self, event):
        self._ball.cycle.emit(1 if event.angleDelta().y() > 0 else -1)

    def paintEvent(self, event):
        t = self._progress
        if not self._codes or t <= 0:
            return
        with QPainter(self) as p:
            p.setRenderHint(QPainter.RenderHint.Antialiasing)
            # 保留主球的位置，透明像素让鼠标可直接点击下层窗口。
            hole = QRect(0, 0, SIZE, SIZE)
            hole.moveCenter(self._origin)
            p.setClipRegion(QRegion(self.rect()) - QRegion(hole, QRegion.RegionType.Ellipse))
            p.setOpacity(min(1.0, t * 1.5))
            for code, point in zip(self._codes, self._points):
                p.save()
                p.translate(QPointF(self._origin) + QPointF(point - self._origin) * t)
                scale = self._size / 80 * (.55 + .45 * t)
                p.scale(scale, scale)
                self._draw_ball(p, code)
                p.restore()

    def _draw_ball(self, p, code):
        q, stale = self._quotes[code]
        color = LINE if code == A_VOLUME else change_color(q.change) if q else MUTED
        if stale:
            color = GOLD
        hover = code == self._hover
        p.setBrush(QColor("#24374e" if hover else "#111c2b"))
        if hover or self._ball.border_visible:
            p.setPen(QPen(QColor("#ffffff" if hover else color), 2 if hover else 1.6))
        else:
            p.setPen(Qt.PenStyle.NoPen)
        p.drawEllipse(QPointF(), 38, 38)
        font = QFont("Microsoft YaHei UI")
        font.setPixelSize(10)
        p.setFont(font)
        p.setPen(QColor(NEUTRAL))
        name = q.short_name if q else A_VOLUME_NAME if code == A_VOLUME else code
        name = p.fontMetrics().elidedText(name, Qt.TextElideMode.ElideRight, 54)
        p.drawText(QRectF(-32, -28, 64, 16), Qt.AlignmentFlag.AlignCenter, name)
        font.setFamily("Segoe UI")
        font.setBold(True)
        font.setPixelSize(16)
        p.setFont(font)
        price = q.primary_text if q else "—"
        while p.fontMetrics().horizontalAdvance(price) > 68 and font.pixelSize() > 10:
            font.setPixelSize(font.pixelSize() - 1)
            p.setFont(font)
        number_color = color
        if isinstance(q, MarketVolume) and not stale and q.volume_change is not None:
            number_color = change_color(q.volume_change)
        p.setPen(QColor(number_color))
        p.drawText(QRectF(-37, -12, 74, 23), Qt.AlignmentFlag.AlignCenter, price)
        p.setPen(QColor(color))
        font.setFamily("Microsoft YaHei UI")
        font.setPixelSize(11)
        font.setBold(False)
        p.setFont(font)
        pct = "未更新" if stale else q.secondary_text if q else "加载中"
        p.drawText(QRectF(-31, 11, 62, 17), Qt.AlignmentFlag.AlignCenter, pct)
