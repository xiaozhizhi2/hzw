r"""离线回归测试。用 .venv\Scripts\python.exe -B -m unittest 运行。"""
import json
import math
import os
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QPoint, QRect, Qt
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication

import data_api as api
import ths_sync
from float_ball import FloatBall
from main_panel import MainPanel
from stock_orbit import StockOrbit, positions
from supermind_export import export_my_watchlist
from watchlist import Watchlist, supermind_codes

A, B = "sh588000", "sz159949"


def quote(code, price=1.301):
    return api.Quote(code, "测试ETF", price, 1.3, 1.3, 1.31, 1.28,
                     price - 1.3, (price - 1.3) / 1.3 * 100, 12, 10, "20261228103000")


class FeedTests(unittest.TestCase):
    @staticmethod
    def index_line(code, lots, wan, stamp):
        fields = [""] * 40
        fields[1], fields[3], fields[6] = code, "2400", str(lots)
        fields[30], fields[37] = stamp, str(wan)
        return f'v_{code}="{"~".join(fields)}";'

    def test_volume_batch_units_and_visibility(self):
        sh = self.index_line("sh000002", 210000000, 32000000, "20261228133009")
        sz = self.index_line("sz399107", 300000000, 70000000, "20261228133006")
        with patch.object(api, "_fetch", return_value=sh + sz) as fetch:
            result = api.fetch_quotes(["sh000002", api.A_VOLUME], include_trend=False)
            fetch.assert_called_once_with("https://qt.gtimg.cn/q=sh000002,sz399107")
            self.assertEqual(set(result), {"sh000002", api.A_VOLUME})
            total = result[api.A_VOLUME]
            self.assertEqual((total.primary_text, total.secondary_text), ("—", "1.020万亿"))
            self.assertEqual(total.volume, 510000000)
            self.assertEqual(total.timestamp, "12-28 13:30:06")
            self.assertEqual(api.format_amount(60789000), "6078.9亿")
            self.assertEqual(api.normalize_code("A 股成交量"), api.A_VOLUME)

    @staticmethod
    def history(code, lots, prior, previous_date="20261225"):
        days = [
            {"date": "20261224", "data": ["1030 3000 1 5"]},
            {"date": "20261228", "data": [f"1030 3000 {lots} 450000000", "1031 3000 9999 600000000"]},
            {"date": previous_date, "data": [f"1030 3000 {prior} 500000000"]},
        ]
        qt = {code: [""] * 30 + ["20261228103030"]}
        return json.dumps({"data": {code: {"qt": qt, "data": days}}})

    def test_volume_compares_lots_at_complete_minute_and_caches_success(self):
        api.fetch_volume_trend.cache_clear()
        self.addCleanup(api.fetch_volume_trend.cache_clear)
        sh, sz = api.A_INDICES
        raw = self.index_line(sh, 400, 60, "20261228103102") + self.index_line(sz, 450, 65, "20261228103057")
        with patch.object(api, "_fetch", side_effect=[
                raw, self.history(sh, 130, 100), self.history(sz, 170, 140), raw]) as fetch:
            q = api.fetch_quotes([api.A_VOLUME])[api.A_VOLUME]
            self.assertEqual(q.primary_text, "+25.00%")
            self.assertEqual(q.trend.amount_delta, -1)
            self.assertEqual(q.trend.previous_date, "20261225")
            self.assertEqual(q.trend.rows, [("1030", 300, 240)])
            self.assertEqual(api.fetch_quotes([api.A_VOLUME])[api.A_VOLUME].trend, q.trend)
            self.assertEqual(fetch.call_count, 4)
        self.assertIsNone(api.volume_pct(10, 0))
        self.assertEqual(api.volume_pct(10, 20), -50)
        self.assertEqual(api.volume_pct(20, 20), 0)

    def test_volume_history_mismatch_and_transient_errors_do_not_poison_cache(self):
        api.fetch_volume_trend.cache_clear()
        self.addCleanup(api.fetch_volume_trend.cache_clear)
        sh, sz = api.A_INDICES
        history = self.history(sh, 10, 20)
        with patch.object(api, "_fetch", side_effect=[
                TimeoutError(), history, self.history(sz, 20, 25, "20261223"),
                history, self.history(sz, 20, 0), history, self.history(sz, 20, 25)]):
            for error in (TimeoutError, ValueError, ValueError):
                with self.assertRaises(error):
                    api.fetch_volume_trend("20261228", "1030")
            trend = api.fetch_volume_trend("20261228", "1030")
            self.assertEqual(trend.rows, [("1030", 30, 45)])

    def test_volume_lunch_break_and_close(self):
        q = api.MarketVolume(quote("sh000002"), quote("sz399107"))
        for stamp, expected in [("092500", None), ("120000", "1130"), ("161505", "1500")]:
            q.sh.time = q.sz.time = "20261228" + stamp
            self.assertEqual(q.trend_key, ("20261228", expected) if expected else None)

    def test_missing_or_mixed_day_never_returns_partial_total(self):
        sh = self.index_line("sh000002", 100, 200, "20261228133009")
        for sz in ("", self.index_line("sz399107", 3, 20, "20261227133006"),
                   self.index_line("sz399107", "", 20, "20261228133006"),
                   self.index_line("sz399107", 5, "NaN", "20261228133006")):
            with patch.object(api, "_fetch", return_value=sh + sz):
                self.assertEqual(api.fetch_quotes([api.A_VOLUME]), {})

    def test_volume_charts_match_by_date_and_timestamp(self):
        sh = [["0930", 1, 200], ["0931", 2, 300], ["0932", 2, 400]]
        sz = [["0930", 1, 400], ["0932", 2, 700]]
        with patch.object(api, "_tencent_minute", side_effect=[
                ("20261228", sh), ("20261228", sz), ("20261228", sh), ("20261227", sz)]):
            self.assertEqual(api.fetch_minute(api.A_VOLUME),
                             ("20261228", [["0930", 600], ["0932", 1100]]))
            self.assertEqual(api.fetch_minute(api.A_VOLUME), ("", []))
        day = "2026-12-28"
        with patch.object(api, "_tencent_kline", side_effect=[
                [[day, 1, 2, 3, 4, 50]], [[day, 2, 3, 4, 5, 70]]]):
            self.assertEqual(api.fetch_kline(api.A_VOLUME), [[day, 120]])

    def minute(self, code, lines):
        node = {"data": {"date": "20261228", "data": lines}}
        raw = json.dumps({"data": {code: node}})
        with patch.object(api, "_fetch", return_value=raw):
            return api.fetch_minute(code)[1]

    def test_minute_strings_and_cumulative_amount(self):
        rows = self.minute(A, ["0930 1.301 248756 32363156.00",
                               "0931 1.298 1306070 169756528.00"])
        self.assertEqual(rows[0][:2], ["0930", 1.301])
        self.assertAlmostEqual(rows[1][4], 169756528 / 1306070 / 100)

    def test_index_has_no_per_share_average(self):
        rows = self.minute("sh000001", ["bad", ["0930", "3548.47", "4702860", "4026928614"]])
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0][4], 0)

    def test_today_etf_kline_has_three_decimals(self):
        fields = [""] * 35
        fields[3], fields[5], fields[30] = "1.301", "1.306", "20261228113000"
        fields[33:35] = ["1.311", "1.281"]
        node = {"qfqday": [["2026-12-28", "1.31", "1.30", "1.31", "1.28", "12"]],
                "qt": {A: fields}}
        with patch.object(api, "_fetch", return_value=json.dumps({"data": {A: node}})):
            self.assertEqual(api.fetch_kline(A)[0][1:5], [1.306, 1.301, 1.311, 1.281])

    def test_us_minute_and_fallback(self):
        with patch.object(api, "_fetch_us_minute", return_value=("fallback", [])) as fallback:
            rows = self.minute("usSOXX", ["0930 142.20 553918"])
            self.assertEqual(rows[0][:2], ["0930", 142.2])
            fallback.assert_not_called()
            with patch.object(api, "_fetch", side_effect=TimeoutError):
                self.assertEqual(api.fetch_minute("ussoxx"), ("fallback", []))

    def test_us_overnight_percent(self):
        q = quote("ussoxx", 141.76)
        fields = [""] * 38
        fields[21:26] = ["139.40", "-1.66", "-2.36", "Dec 27 10:39PM EST", "Dec 24 01:00PM EST"]
        fields[35] = "141.76"
        api._apply_us_night(fields, q)
        self.assertAlmostEqual(q.change, -2.36)
        self.assertAlmostEqual(q.change_pct, -1.66, places=2)

    def test_us_new_year_and_short_reply(self):
        fields = [""] * 26
        fields[21:26] = ["110", "10", "10", "Jan 01 01:00AM EST", "Dec 31 04:00PM EST"]
        q = quote("usnvda", 100)
        api._apply_us_night(fields, q)
        self.assertEqual((q.price, q.prev_close), (110, 100))
        fields[24], fields[25] = fields[25], fields[24]
        q = quote("usnvda", 100)
        api._apply_us_night(fields, q)
        self.assertEqual(q.price, 100)


class WatchlistTests(unittest.TestCase):
    def test_volume_survives_pc_merge_and_cloud_import(self):
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ, {"LOCALAPPDATA": tmp}):
            watch = Watchlist(str(Path(tmp) / "watch.json"))
            watch.save([A, api.A_VOLUME])
            with patch.object(ths_sync, "read_ths_codes", return_value=([A, B], 0)):
                self.assertEqual(ths_sync.sync(watch)["added"], 1)
                self.assertEqual(ths_sync.sync(watch)["added"], 0)
                self.assertEqual(watch.codes, [A, api.A_VOLUME, B])
            watch.import_supermind(json.dumps({"source": "SuperMind", "group": "我的自选",
                                               "symbols": ["159949.SZ"]}))
            self.assertEqual(Watchlist(watch.path).codes, [B, api.A_VOLUME])

    def test_supermind_selects_personal_group_and_preserves_market_and_order(self):
        sectors = Mock()
        sectors.to_dict.return_value = [
            {"name": "热门推荐", "symbol": ["600000.SH"]},
            {"name": "我的自选", "symbol": ["000001.SH", "000001.SZ", "920001.BJ",
                                         "000001.SZ", "SOXX.US", "000660.KR"]},
        ]
        snapshot = export_my_watchlist(sectors)
        sectors.to_dict.assert_called_once_with("records")
        self.assertEqual(supermind_codes(snapshot),
                         ["sh000001", "sz000001", "bj920001", "ussoxx", "kr000660"])
        sectors.to_dict.return_value = [{"name": "热门推荐", "symbol": ["600000.SH"]}]
        with self.assertRaises(ValueError):
            export_my_watchlist(sectors)

    def test_reject_unusable_supermind_response(self):
        with tempfile.TemporaryDirectory() as tmp:
            watch = Watchlist(str(Path(tmp) / "watch.json"))
            watch.add(A)
            for raw in ("登录已失效", "{}", '{"source":"SuperMind","group":"其他","symbols":["600000.SH"]}',
                        '{"source":"SuperMind","group":"我的自选","symbols":[]}',
                        '{"source":"SuperMind","group":"我的自选","symbols":["000001.SH","unknown"]}'):
                with self.assertRaises(ValueError):
                    watch.import_supermind(raw)
                self.assertEqual(Watchlist(watch.path).codes, [A])

    def test_failed_write_does_not_change_watchlist(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "watchlist.json"
            watch = Watchlist(str(path))
            watch.add(A)
            with patch("watchlist.os.replace", side_effect=OSError):
                with self.assertRaises(OSError):
                    watch.add(B)
            self.assertEqual(watch.codes, [A])
            self.assertEqual(Watchlist(str(path)).codes, [A])
            self.assertEqual(list(path.parent.iterdir()), [path])

    def test_malformed_file_is_not_overwritten(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "watchlist.json"
            path.write_text("{bad", encoding="utf8")
            with self.assertRaises(OSError):
                Watchlist(str(path)).add(A)
            self.assertEqual(path.read_text(encoding="utf8"), "{bad")


class LayoutTests(unittest.TestCase):
    def test_ring_is_centered(self):
        screen = QRect(0, 0, 1280, 752)
        center = screen.center()
        size, points = positions(center, screen, 10)
        self.assertEqual(len(points), 10)
        self.assertEqual(size, 80)
        for i in range(5):
            self.assertEqual(points[i] + points[i + 5], center * 2)

    def test_fits_edges_corners_and_secondary_monitor(self):
        for screen in (QRect(0, 0, 1280, 752), QRect(-1920, 0, 1920, 1032), QRect(2560, 0, 1200, 700)):
            for x in (screen.left()+44, screen.center().x(), screen.right()-68):
                for y in (screen.top()+44, screen.center().y(), screen.bottom()-44):
                    center = QPoint(x, y)
                    for n in (1, 2, 10, 23, 120):
                        size, points = positions(center, screen, n)
                        self.assertEqual(len(points), n)
                        margin = size // 2
                        for i, p in enumerate(points):
                            self.assertTrue(screen.adjusted(margin, margin, -margin, -margin).contains(p))
                            self.assertGreater(math.hypot(x-p.x(), y-p.y()), 44 + margin)
                            for other in points[:i]:
                                self.assertGreaterEqual(math.hypot(p.x()-other.x(), p.y()-other.y()), size)


class PanelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.watch = Watchlist(os.path.join(tmp.name, "test.json"))
        self.watch.codes = [A, B]
        self.panel = MainPanel(self.watch)
        self.panel.setAttribute(Qt.WidgetAttribute.WA_DontShowOnScreen)
        self.addCleanup(self.panel.deleteLater)
        self.addCleanup(self.panel.shutdown)

    def test_cycle_immediately_notifies_ball(self):
        panel = self.panel
        panel.on_quotes({A: quote(A), B: quote(B)})
        changed = []
        panel.active_changed.connect(changed.append)
        panel.cycle_active(1)
        self.assertEqual(changed, [B])
        self.assertEqual(panel._table.currentRow(), 1)

    def test_order_and_deleted_late_quote(self):
        panel = self.panel
        panel.on_quotes({B: quote(B), A: quote(A)})
        self.assertEqual(panel._rows, {A: 0, B: 1})
        panel._remove_code(B)
        panel.on_quotes({A: quote(A), B: quote(B)})
        self.assertNotIn(B, panel._rows)
        self.assertNotIn(B, panel._quotes)

    def test_empty_watchlist_and_first_add(self):
        panel = self.panel
        panel._remove_code(B)
        panel._remove_code(A)
        self.assertIsNone(panel._active)
        panel._add_direct(A)
        self.assertEqual(panel._active, A)
        self.assertEqual(panel._chart.key, (A, "minute"))
        self.assertEqual(panel._table.rowCount(), 1)

    def test_partial_failure_and_etf_precision(self):
        panel = self.panel
        panel.on_quotes({A: quote(A), B: quote(B)})
        panel.on_quotes({B: quote(B)})
        self.assertIn(A, panel._quotes)
        self.assertEqual(panel._table.item(0, 2).text(), "1.301")
        self.assertIn(A, panel._stale)
        panel._on_batch([A], {A: quote(A)})
        self.assertFalse(panel._stale)

    def test_repeat_quotes_skip_repaint_but_stale_recovery_notifies(self):
        changed = Mock()
        self.panel.watch_changed.connect(changed)
        for data in ({A: quote(A)}, {A: quote(A)}, {}, {}, {A: quote(A)}):
            self.panel._on_batch([A], data)
        self.assertEqual(changed.call_count, 3)
        self.assertNotIn(A, self.panel._stale)

    def test_ball_switch_stale_and_clear(self):
        ball = FloatBall()
        self.addCleanup(ball.deleteLater)
        ball.setAttribute(Qt.WidgetAttribute.WA_DontShowOnScreen)
        ball._show_fx = True
        ball.show()
        self.panel.quote_changed.connect(ball.show_quote)
        self.panel.on_quotes({A: quote(A), B: quote(B, 1.5)})
        self.assertEqual(ball._quote.code, A)
        self.panel.cycle_active(1)
        self.assertEqual(ball._quote.code, B)
        self.assertEqual(ball._jump_amp, 0)
        self.assertTrue(ball._fx_timer.isActive())
        self.panel.on_quotes({})
        self.assertTrue(ball._stale)
        self.assertFalse(ball._fx_timer.isActive())
        self.panel._remove_code(B)
        self.panel._remove_code(A)
        self.assertIsNone(ball._quote)
        ball.hide()

    def wait_for(self, predicate):
        end = time.monotonic() + 2
        while not predicate() and time.monotonic() < end:
            QTest.qWait(10)
        self.assertTrue(predicate())

    def make_orbit(self):
        ball = FloatBall()
        self.addCleanup(ball.deleteLater)
        ball.setAttribute(Qt.WidgetAttribute.WA_DontShowOnScreen)
        ball.move(350, 350)
        ball.show()
        self.panel.quote_changed.connect(ball.show_quote)
        orbit = StockOrbit(ball, self.panel.surrounding_quotes)
        orbit.setAttribute(Qt.WidgetAttribute.WA_DontShowOnScreen)
        self.panel.active_changed.connect(orbit.refresh)
        self.panel.watch_changed.connect(orbit.refresh)
        orbit.selected.connect(self.panel.set_active)
        self.panel.on_quotes({c: quote(c) for c in self.watch.codes})
        return ball, orbit

    def test_volume_ball_select_stale_and_switch_back(self):
        ball, orbit = self.make_orbit()
        panel = self.panel
        panel._search.setText("A股成交量")
        panel._on_add()
        trend = api.VolumeTrend("20261228", "20261225", [("1030", 24, 32)], 13.4)
        volume = api.MarketVolume(quote("sh000002"), quote("sz399107"), trend)
        panel._on_batch([api.A_VOLUME], {api.A_VOLUME: volume})
        self.assertEqual(panel._price.text(), "-25.00%")
        self.assertIn("20万元", panel._change.text())
        self.assertIn("+13.4亿", panel._amount_delta.text())
        self.assertIn("平 0", panel._breadth.text())
        self.assertIn("已刷新", panel._connection.text())
        panel.set_active(A)
        orbit.toggle()
        self.wait_for(lambda: orbit._progress == 1)
        self.assertEqual(orbit._codes[0], api.A_VOLUME)
        QTest.mouseClick(orbit, Qt.MouseButton.LeftButton, pos=orbit._points[0])
        self.assertIs(ball._quote, volume)
        self.assertFalse(ball._fx_timer.isActive())
        self.assertIn("24 手", ball.toolTip())
        self.assertIn("12-25", ball.toolTip())
        self.assertEqual(panel._tabs.tabText(1), "日量")
        panel._chart.set_data(trend.date, trend.rows)
        self.assertEqual(panel._chart._lines["上日同期"][0], [32])
        self.assertGreater(panel._chart._high, 32)
        self.assertFalse(panel._chart.grab().isNull())
        for i in range(4):
            panel._tabs.setCurrentIndex(i)
            panel._chart.set_data("20261228", [["0930" if not i else "2026-12-28", 24]])
            self.assertFalse(panel._chart.grab().isNull())
        panel._on_batch([api.A_VOLUME], {})
        self.assertTrue(ball._stale)
        self.assertIs(ball._quote, volume)
        self.assertIn("未更新", ball.toolTip())
        panel._remove_code(api.A_VOLUME)
        self.assertEqual(panel._tabs.tabText(1), "日 K")
        self.assertEqual(panel._metric_titles[0].text(), "今开")
        self.assertEqual(self.watch.codes, [A, B])
        ball.hide()

    def test_slow_history_never_holds_current_quotes_or_replaces_removed_volume(self):
        release = threading.Event()
        started = threading.Event()
        volume = api.MarketVolume(quote("sh000002"), quote("sz399107"))
        trend = api.VolumeTrend("20261228", "20261225", [("1030", 24, 32)], 13.4)

        def delayed(*_):
            started.set()
            release.wait(3)
            return trend

        self.panel._add_direct(api.A_VOLUME)
        with patch.object(api, "fetch_quotes", return_value={A: quote(A), B: quote(B), api.A_VOLUME: volume}), \
                patch.object(api, "fetch_volume_trend", side_effect=delayed):
            try:
                self.panel.start()
                self.wait_for(started.is_set)
                self.assertIn(A, self.panel._quotes)
                self.assertIn("20万元", self.panel._change.text())
                self.panel._remove_code(api.A_VOLUME)
                release.set()
                self.wait_for(lambda: not self.panel.loader._trend_busy)
                self.assertNotIn(api.A_VOLUME, self.panel._quotes)
            finally:
                release.set()
                self.panel.shutdown()

    def test_same_minute_shares_history_with_chart(self):
        panel = self.panel
        panel._add_direct(api.A_VOLUME)
        volume = api.MarketVolume(quote("sh000002"), quote("sz399107"))
        trend = api.VolumeTrend("20261228", "20261225", [("1030", 24, 32)], 13.4)
        with patch.object(api, "fetch_quotes", side_effect=lambda *a, **kw: {api.A_VOLUME: volume}), \
                patch.object(api, "fetch_volume_trend", return_value=trend) as fetch, \
                patch.object(api, "fetch_minute") as minute:
            panel.start()
            panel.show()
            self.wait_for(lambda: panel._chart.rows == trend.rows)
            panel.refresh()
            self.wait_for(lambda: not panel.loader._busy)
            self.assertEqual(panel._price.text(), "-25.00%")
            minute.assert_not_called()
            fetch.assert_called_once_with("20261228", "1030")
            panel.shutdown()

    def test_pressed_orbit_keeps_rank_but_updates_quote(self):
        self.panel._add_direct("ussoxx")
        self.panel.set_active(A)
        ball, orbit = self.make_orbit()
        orbit.toggle()
        self.wait_for(lambda: orbit._progress == 1)
        pos = orbit._points[0]
        QTest.mousePress(orbit, Qt.MouseButton.LeftButton, pos=pos)
        self.panel._on_batch(["ussoxx"], {"ussoxx": quote("ussoxx", 2.0)})
        self.assertEqual(orbit._codes[0], B)
        self.assertEqual(orbit._quotes["ussoxx"][0].price, 2.0)
        QTest.mouseRelease(orbit, Qt.MouseButton.LeftButton, pos=pos)
        self.assertEqual(ball._code, B)
        self.assertEqual(orbit._codes[0], "ussoxx")
        ball.hide()

    def test_restore_settings_and_disconnected_screen(self):
        with tempfile.TemporaryDirectory() as tmp, patch("float_ball._config_path", return_value=tmp + "/cfg"):
            path = Path(tmp) / "cfg"
            path.write_text('{"position": [123, 123], "opacity": 60, "active": "avol"}', encoding="utf-8")
            ball = FloatBall()
            self.addCleanup(ball.deleteLater)
            ball.restore_position()
            self.assertEqual(ball.pos(), QPoint(123, 123))
            self.assertEqual(ball.saved_code, "avol")
            ball.remember_code(A)
            ball.remember_code(B)
            ball.flush_settings()
            cfg = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual((cfg["active"], cfg["opacity"], cfg["position"]), (B, 60, [123, 123]))
            ball._config["position"] = [-50000, 45000]
            ball.restore_position()
            self.assertTrue(self.app.primaryScreen().availableGeometry().contains(ball.geometry()))

    def test_expand_select_update_and_collapse(self):
        self.panel._add_direct("ussoxx")
        self.panel.set_active(A)
        ball, orbit = self.make_orbit()
        anchor = ball.pos()
        with patch.object(api, "fetch_quotes") as fetch:
            ball.spread_action.trigger()
            self.wait_for(lambda: orbit._progress == 1)
            self.assertEqual(orbit._codes, [B, "ussoxx"])
            QTest.mouseClick(orbit, Qt.MouseButton.LeftButton, pos=orbit._points[0])
            self.assertEqual(ball._code, B)
            self.assertEqual(orbit._codes, [A, "ussoxx"])
            self.panel._on_batch([A], {A: quote(A, 1.399)})
            self.assertEqual(orbit._quotes[A][0].price, 1.399)
            self.panel._on_batch([A], {})
            self.assertTrue(orbit._quotes[A][1])
            self.panel._remove_code("ussoxx")
            self.assertEqual(orbit._codes, [A])
            orbit.toggle()
            self.wait_for(lambda: not orbit.isVisible())
            self.assertEqual(ball.pos(), anchor)
            self.assertEqual(ball._code, B)
            fetch.assert_not_called()

    def test_supermind_replaces_list_and_updates_open_orbit(self):
        ball, orbit = self.make_orbit()
        orbit.toggle()
        payload = json.dumps({"source": "SuperMind", "group": "我的自选",
                              "symbols": ["159949.SZ", "000001.SH"]})
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ, {"LOCALAPPDATA": tmp}):
            self.panel.import_supermind(payload)
            self.panel.import_supermind(payload)
            backups = list(Path(tmp).rglob("watchlist-before-ths-*.json"))
            self.assertEqual(len(backups), 1)
            self.assertEqual(Watchlist(str(backups[0])).codes, [A, B])
            self.assertEqual(Watchlist(self.watch.path).codes, [B, "sh000001"])
            self.assertEqual(self.panel._rows, {B: 0, "sh000001": 1})
            self.assertNotIn(A, self.panel._quotes)
            self.assertEqual(ball._code, B)
            self.assertEqual(orbit._codes, ["sh000001"])
            ball.hide()

    def test_reverse_animation_hide_and_single_stock(self):
        ball, orbit = self.make_orbit()
        orbit.toggle()
        self.wait_for(lambda: orbit._progress > 0)
        orbit.toggle()
        self.wait_for(lambda: not orbit.isVisible())
        orbit.toggle()
        ball.hide()
        self.assertFalse(orbit.expanded)
        self.assertFalse(orbit.isVisible())
        orbit.toggle()
        self.assertTrue(ball.isVisible())
        self.panel._remove_code(B)
        self.assertFalse(orbit.isVisible())

    def test_delayed_chart_does_not_replace_new_selection(self):
        release = threading.Event()
        started = threading.Event()
        calls = []

        def minute(code):
            calls.append(code)
            if code == A:
                started.set()
                release.wait(2)
            return "20261228", [["0930", 1 if code == A else 2, 10, 10, 0]]

        panel = self.panel
        with patch.object(api, "fetch_minute", side_effect=minute), \
                patch.object(api, "fetch_kline", return_value=[]) as kline, \
                patch.object(api, "fetch_quotes", return_value={}):
            try:
                panel.start()
                self.assertIsNone(panel.loader._target)
                panel.show()
                self.wait_for(started.is_set)
                panel.cycle_active(1)
                self.wait_for(lambda: bool(panel._chart.rows))
                release.set()
                self.wait_for(lambda: not panel.loader._loading)
                self.assertEqual(panel._chart.rows[0][1], 2)
                self.assertEqual(calls, [A, B])
                kline.assert_not_called()
                panel._tabs.setCurrentIndex(2)
                self.assertFalse(panel._chart.rows)
                self.wait_for(lambda: kline.called)
                kline.assert_called_once_with(B, "week", 160)
                panel.hide()
                self.assertIsNone(panel.loader._target)
                self.assertFalse(panel.loader._periodic.isActive())
            finally:
                release.set()
                panel.shutdown()

    def test_slow_market_does_not_block_other_markets(self):
        release = threading.Event()

        def fetch(codes, retries):
            if codes == ["ussoxx"]:
                release.wait(2)
            return {code: quote(code) for code in codes}

        self.panel._add_direct("ussoxx")
        with patch.object(api, "fetch_quotes", side_effect=fetch):
            try:
                self.panel.start()
                self.wait_for(lambda: A in self.panel._quotes)
                self.assertNotIn("ussoxx", self.panel._quotes)
                release.set()
                self.wait_for(lambda: "ussoxx" in self.panel._quotes)
            finally:
                release.set()
                self.panel.shutdown()

    def test_active_chart_refresh_and_error_recovery(self):
        panel = self.panel
        first = [["0930", 1.301, 100, 13010, 1.301]]
        second = first + [["0931", 1.303, 200, 26040, 1.302]]
        with patch.object(api, "fetch_minute", side_effect=[
                ("20261228", first), ("", []), ("20261228", second),
        ]), patch.object(api, "fetch_quotes", return_value={}):
            panel.start()
            panel.show()
            self.wait_for(lambda: panel._chart.rows == first)
            self.assertTrue(panel.loader._periodic.isActive())
            panel.loader._periodic.timeout.emit()
            self.wait_for(lambda: "刷新失败" in panel._chart.message)
            self.assertEqual(panel._chart.rows, first)
            panel.refresh()
            self.wait_for(lambda: panel._chart.rows == second)
            self.assertEqual(panel._chart.message, "")
            panel.hide()
            panel.shutdown()
