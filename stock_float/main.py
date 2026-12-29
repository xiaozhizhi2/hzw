"""自选行情悬浮球入口。

运行：.venv\\Scripts\\python.exe main.py
"""
from __future__ import annotations

import ctypes
import ctypes.wintypes
import sys

from PySide6.QtCore import QAbstractNativeEventFilter
from PySide6.QtGui import QFont
from PySide6.QtWidgets import QApplication

from float_ball import FloatBall
from main_panel import MainPanel
from stock_orbit import StockOrbit
from watchlist import Watchlist

MOD_ALT = 0x0001
MOD_SHIFT = 0x0004
MOD_NOREPEAT = 0x4000
WM_HOTKEY = 0x0312
HOTKEY_TOGGLE = 1  # Alt+D 显示/隐藏悬浮球
HOTKEY_CYCLE = 2   # Alt+S 下一个自选股
HOTKEY_CYCLE_PREV = 3  # Alt+Shift+S 上一个自选股
HOTKEY_SPREAD = 4  # Alt+F 展开/收起其余自选


class HotkeyFilter(QAbstractNativeEventFilter):
    """全局热键（RegisterHotKey）：焦点在其他应用时也生效。"""

    def __init__(self, on_toggle, on_cycle, on_spread):
        super().__init__()
        self._on_toggle = on_toggle
        self._on_cycle = on_cycle
        self._on_spread = on_spread

    def nativeEventFilter(self, event_type, message):
        if event_type in ("windows_generic_MSG", "windows_dispatcher_MSG"):
            msg = ctypes.wintypes.MSG.from_address(int(message))
            if msg.message == WM_HOTKEY:
                if msg.wParam == HOTKEY_SPREAD:
                    self._on_spread()
                    return True
                if msg.wParam == HOTKEY_TOGGLE:
                    self._on_toggle()
                    return True
                if msg.wParam == HOTKEY_CYCLE:
                    self._on_cycle(1)
                    return True
                if msg.wParam == HOTKEY_CYCLE_PREV:
                    self._on_cycle(-1)
                    return True
        return False

DARK_QSS = """
* { font-family:'Microsoft YaHei UI'; font-size:13px; color:#d7e0ec; }
QMainWindow, QWidget { background:#0e151f; }
QFrame#surface { background:#151f2c; border:1px solid #283649; border-radius:8px; }
QLabel, QTabBar, MarketChart { background:transparent; }
QLabel#muted { color:#92a5bb; font-size:12px; }
QLabel#section { color:#edf3fc; font-weight:600; font-size:15px; }
QLabel#name { color:#edf3fc; font-weight:600; font-size:18px; }
QLabel#price { font-family:'Segoe UI'; font-weight:600; font-size:33px; padding-right:8px; }
QLabel#change { font-family:'Segoe UI'; font-weight:600; font-size:17px; }
QLabel#metric { color:#e4ebf5; font-weight:500; }
QLineEdit, QPushButton {
    border:1px solid #304055; border-radius:5px; padding:7px 12px;
    background:#1a2738; selection-background-color:#31547d;
}
QLineEdit { background:#151f2c; }
QLineEdit:focus { border-color:#6dafff; }
QPushButton:hover { background:#253952; border-color:#48658a; }
QPushButton:pressed { background:#304a6b; }
QPushButton:disabled { color:#58697d; }
QPushButton#primary { color:#0c1a2c; background:#80bdff; border-color:#80bdff; font-weight:600; }
QPushButton#primary:hover { background:#a4ceff; }
QPushButton#refresh { padding:4px 12px; font-size:12px; }
QTableWidget {
    border:none; background:#151f2c; alternate-background-color:#182332;
    outline:none; selection-background-color:#263e59;
}
QTableWidget::item { padding:0 4px; }
QTableWidget::item:selected { background:#263e59; }
QTableWidget::item:hover:!selected { background:#202e41; }
QHeaderView, QHeaderView::section {
    background:#1b2839; color:#91a3b9; font-size:12px; border:none; padding:7px 2px;
}
QTabBar::tab {
    color:#94a7be; padding:6px 18px; border:none; border-bottom:2px solid #2a394c;
}
QTabBar::tab:selected { color:#85c1ff; border-bottom-color:#76baff; }
QTabBar::tab:hover { color:#d7e0ec; }
QTabBar::tab:disabled { color:#54677f; border-bottom-color:#2a394c; }
QMenu, QToolTip { background:#1d2a3b; color:#e3ebf6; border:1px solid #34465c; padding:4px; }
QMenu::item { padding:6px 18px; }
QMenu::item:selected { background:#30455f; }
QScrollBar:vertical { background:#151f2c; width:8px; }
QScrollBar::handle:vertical { background:#3b4c62; min-height:24px; border-radius:4px; }
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height:0; }
"""


def main() -> int:
    # 单实例：已有一份在跑就退出，避免多份重复注册热键，导致 Alt+D 被别的实例吃掉
    _mutex = ctypes.windll.kernel32.CreateMutexW(None, False, "StockFloatBall_SingleInstance")
    if ctypes.windll.kernel32.GetLastError() == 183:  # ERROR_ALREADY_EXISTS
        return 0

    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    app.setStyleSheet(DARK_QSS)
    app.setFont(QFont("Microsoft YaHei", 10))

    watchlist = Watchlist()
    panel = MainPanel(watchlist)
    ball = FloatBall()
    orbit = StockOrbit(ball, panel.surrounding_quotes)
    orbit.selected.connect(panel.set_active)
    panel.watch_changed.connect(orbit.refresh)
    panel.active_changed.connect(orbit.refresh)

    # 悬浮球 ↔ 面板联动
    ball.toggled.connect(lambda: panel.setVisible(not panel.isVisible()))
    ball.cycle.connect(panel.cycle_active)
    ball.quit_requested.connect(app.quit)

    panel.quote_changed.connect(ball.show_quote)
    if ball.saved_code in watchlist.codes:
        panel.set_active(ball.saved_code)
    panel.active_changed.connect(ball.remember_code)
    app.aboutToQuit.connect(ball.flush_settings)

    # 由系统过滤按住不放的重复消息，允许连续按两次反向播放动画。
    user32 = ctypes.windll.user32
    registered = []
    for key, modifiers, letter in (
        (HOTKEY_TOGGLE, MOD_ALT, "D"),
        (HOTKEY_CYCLE, MOD_ALT, "S"),
        (HOTKEY_CYCLE_PREV, MOD_ALT | MOD_SHIFT, "S"),
        (HOTKEY_SPREAD, MOD_ALT, "F"),
    ):
        if user32.RegisterHotKey(None, key, modifiers | MOD_NOREPEAT, ord(letter)):
            registered.append(key)
        elif key == HOTKEY_SPREAD:
            ball.spread_action.setText("展开 / 收起自选（Alt+F 已占用）")
            panel.update_status("Alt+F 已占用，可右键悬浮球展开")
    hotkey_filter = HotkeyFilter(
        lambda: ball.setVisible(not ball.isVisible()),
        panel.cycle_active,
        orbit.toggle,
    )
    app.installNativeEventFilter(hotkey_filter)
    def unregister_hotkeys():
        for key in registered:
            user32.UnregisterHotKey(None, key)

    app.aboutToQuit.connect(unregister_hotkeys)

    ball.restore_position()
    # 隐藏状态重启时仍可用 Alt+D 唤出。热键不可用时保留可见入口。
    if "--hidden" not in sys.argv or HOTKEY_TOGGLE not in registered:
        ball.show()

    panel.start()
    if not watchlist.codes:
        panel.show()

    app.aboutToQuit.connect(panel.shutdown)
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
