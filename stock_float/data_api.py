"""行情接口封装：实时行情、K线、分时。

A股/港股/美股数据源（腾讯）：
- 实时: https://qt.gtimg.cn/q=<code>
- K线: https://web.ifzq.gtimg.cn/appstock/app/fqkline/get?param=<code>,<period>,,,<count>,qfq
- 分时: https://web.ifzq.gtimg.cn/appstock/app/minute/query?code=<code>

韩国（KRX）数据源（Naver，代码以 kr 开头，如 kr005930 / krKOSPI）：
- 实时: https://polling.finance.naver.com/api/realtime/domestic/{stock|index}/<codes>
- K线: https://fchart.stock.naver.com/sise.nhn?symbol=<code>&timeframe=<period>&count=<n>
- 分时: https://api.stock.naver.com/chart/domestic/{index|item}/<symbol>/minute

美股（代码以 us 开头，如 usSOX 费城半导体指数）：
- 实时: https://hq.sinajs.cn/list=gb_<symbol>
- K线/分时：腾讯 usfqkline / UsMinute，缺数据时回退到雪球

外盘期货（代码以 hf 开头，如 hfNQ 纳斯达克100期货）/ 上金所现货（gds 开头，如 gdsAU9999）：
- 实时: https://hq.sinajs.cn/list=hf_<symbol> / gds_<symbol>
- 期货K线/分时: https://stock2.finance.sina.com.cn/futures/api/jsonp.php/.../GlobalFuturesService.get{GlobalFuturesDailyKLine|GlobalFuturesMinLine}?symbol=<symbol>
"""
from __future__ import annotations

import datetime as _dt
import http.cookiejar
import json
import math
import re
import time
import urllib.parse
import urllib.request
from dataclasses import dataclass, replace
from functools import lru_cache
from typing import Optional

HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
TIMEOUT = 5
A_VOLUME = "avol"
A_VOLUME_NAME = "A股成交量"
A_INDICES = ("sh000002", "sz399107")  # 上证 A 股指数、深证 A 股指数

_PERIOD_KEYS = {
    "day": ("qfqday", "day"),
    "week": ("qfqweek", "week"),
    "month": ("qfqmonth", "month"),
}


@dataclass
class Quote:
    """行情快照。time 为行情源给出的时间，各市场时区可能不同。"""

    code: str
    name: str
    price: float
    prev_close: float
    open: float
    high: float
    low: float
    change: float
    change_pct: float
    volume: float  # 手
    amount: float  # 万元
    time: str  # yyyymmddHHMMSS
    overnight: bool = False

    @property
    def is_up(self) -> bool:
        return self.change >= 0

    @property
    def short_name(self) -> str:
        """ETF 类名称只取 'ETF' 前部分，避免悬浮球/表格溢出。"""
        return self.name.partition("ETF")[0].strip() or self.name

    @property
    def primary_text(self) -> str:
        return f"{self.price:.{decimals(self.code)}f}"

    @property
    def secondary_text(self) -> str:
        return f"{self.change_pct:+.2f}%"

    @property
    def timestamp(self) -> str:
        t = self.time
        if len(t) != 14 or not t.isdigit():
            return ""
        return f"{t[4:6]}-{t[6:8]} {t[8:10]}:{t[10:12]}:{t[12:]}"


def format_lots(lots: float) -> str:
    if lots >= 1e8:
        return f"{lots / 1e8:.3f}亿手"
    if lots >= 1e4:
        return f"{lots / 1e4:.2f}万手"
    return f"{lots:,.0f}手"


def format_amount(wan: float) -> str:
    """输入万元，悬浮球用紧凑的金额单位。"""
    if wan >= 1e8:
        return f"{wan / 1e8:.3f}万亿"
    if wan >= 1e4:
        return f"{wan / 1e4:.1f}亿"
    return f"{wan:,.0f}万"


def volume_pct(current: float, previous: float | None) -> float | None:
    if not previous or previous <= 0 or current <= 0:
        return None
    return round((current - previous) * 100 / previous, 2) or 0.0


@dataclass(frozen=True)
class VolumeTrend:
    date: str
    previous_date: str
    rows: list[tuple[str, float, float | None]]  # 分钟、当日累计手数、上一交易日同期手数
    amount_delta: float | None  # 同期成交额之差（亿元）

    @property
    def key(self) -> tuple[str, str]:
        return self.date, self.rows[-1][0]


@dataclass(frozen=True)
class MarketVolume:
    """沪深 A 股实时量额与上一交易日同期对比，不参与证券涨跌统计。"""
    sh: Quote
    sz: Quote
    trend: VolumeTrend | None = None
    code = A_VOLUME
    name = short_name = A_VOLUME_NAME

    @property
    def timestamp(self) -> str:
        return min(self.sh.timestamp, self.sz.timestamp)

    @property
    def volume(self) -> float:
        return self.sh.volume + self.sz.volume

    @property
    def amount(self) -> float:
        return self.sh.amount + self.sz.amount

    @property
    def trend_key(self) -> tuple[str, str] | None:
        stamp = min(self.sh.time, self.sz.time)
        minute = stamp[8:12]
        if minute < "0930":
            return None
        if "1130" < minute < "1300":
            minute = "1130"
        return stamp[:8], min(minute, "1500")

    @property
    def volume_change(self) -> float | None:
        if not self.trend:
            return None
        _, current, previous = self.trend.rows[-1]
        return volume_pct(current, previous)

    @property
    def primary_text(self) -> str:
        pct = self.volume_change
        return f"{pct:+.2f}%" if pct is not None else "—"

    @property
    def secondary_text(self) -> str:
        return format_amount(self.amount)

    @property
    def tooltip(self) -> str:
        comparison = "暂无上一交易日同期数据"
        if self.trend and self.volume_change is not None:
            stamp, current, previous = self.trend.rows[-1]
            date = self.trend.previous_date
            comparison = (f"{stamp[:2]}:{stamp[2:]}  较上个交易日 {date[4:6]}-{date[6:]} 同期  "
                          f"{self.primary_text}\n当日 {current:,.0f} 手   上日 {previous:,.0f} 手")
            if self.trend.amount_delta is not None:
                comparison += f"\n同期成交额变化 {self.trend.amount_delta:+,.2f} 亿元"
        return (f"沪深 A 股（不含北交所）  {self.timestamp}\n"
                f"{comparison}\n最新成交量 {self.volume:,.0f} 手   成交额 {self.amount / 1e4:,.2f} 亿元\n"
                f"沪市 {format_lots(self.sh.volume)}   深市 {format_lots(self.sz.volume)}")


Snapshot = Quote | MarketVolume


def decimals(code: str) -> int:
    if code.startswith(("sh5", "sz1")):
        return 3
    if code.startswith("kr") and code[2:].isdigit():
        return 0
    return 2


def normalize_code(code: str) -> Optional[str]:
    """'600000' / 'sh600000' / 'kr005930' => 规范化代码；按代码段自动推导市场前缀。"""
    code = code.strip().lower()
    if code.replace(" ", "") in (A_VOLUME, "a股成交量", "沪深a股成交量", "沪深成交量", "成交量"):
        return A_VOLUME
    if re.fullmatch(r"(sh|sz|bj)\d{6}", code):
        return code
    # 韩国：kr + 6位代码，或 kr + KOSPI/KOSDAQ 指数
    if re.fullmatch(r"kr(\d{6}|kospi|kosdaq)", code):
        return code
    if code in ("kospi", "kosdaq"):
        return "kr" + code
    # 美股：us + 代码（usSOX / usNVDA）
    if re.fullmatch(r"us[a-z0-9.\-]{1,10}", code):
        return code
    if code == "sox":  # 费城半导体指数的简写
        return "ussox"
    # 外盘期货：hf + 代码（hfNQ）；上金所现货：gds + 代码（gdsAU9999）
    if re.fullmatch(r"hf[a-z0-9]{1,8}", code):
        return code
    if re.fullmatch(r"gds[a-z0-9]{1,8}", code):
        return code
    if not re.fullmatch(r"\d{6}", code):
        return None
    if code.startswith(("6", "9")):
        return "sh" + code
    if code.startswith(("0", "3")):
        return "sz" + code
    if code.startswith(("4", "8")):
        return "bj" + code
    if code.startswith("5"):
        return "sh" + code  # 沪市基金/ETF（如 589800）
    if code.startswith("1"):
        return "sz" + code  # 深市基金/债券（如 159915）
    return None


def _fetch(url: str, encoding: str = "gbk", headers: dict | None = None) -> str:
    req = urllib.request.Request(url, headers=headers or HEADERS)
    with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
        return resp.read().decode(encoding, errors="ignore")


def _is_kr(code: str) -> bool:
    return code.lower().startswith("kr")


def _is_us(code: str) -> bool:
    return code.lower().startswith("us") and len(code) > 2


US_HEADERS = {"User-Agent": HEADERS["User-Agent"], "Referer": "https://finance.sina.com.cn"}
US_INDEX_SYMBOLS = {"SOX", "IXIC", "INX", "DJI", "NDX", "RUT", "SPX"}
_XQ_SYMBOL_CACHE: dict[str, str] = {}
_xq_opener: urllib.request.OpenerDirector | None = None


def _us_symbol(code: str) -> str:
    """'ussox' => 雪球代码 '.SOX'（指数加前缀点，个股用原生代码）。"""
    symbol = code[2:].upper()
    if symbol in _XQ_SYMBOL_CACHE:
        return _XQ_SYMBOL_CACHE[symbol]
    resolved = "." + symbol if symbol in US_INDEX_SYMBOLS else symbol
    _XQ_SYMBOL_CACHE[symbol] = resolved
    return resolved


def _xq_json(url: str) -> dict:
    """雪球接口：首次访问首页拿 cookie，之后复用同一个 opener。"""
    global _xq_opener
    if _xq_opener is None:
        jar = http.cookiejar.CookieJar()
        opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
        opener.addheaders = [
            ("User-Agent", HEADERS["User-Agent"]),
            ("Referer", "https://xueqiu.com/"),
        ]
        try:
            with opener.open("https://xueqiu.com/", timeout=TIMEOUT) as response:
                response.read()
        except Exception:
            pass
        _xq_opener = opener
    with _xq_opener.open(url, timeout=TIMEOUT) as response:
        return json.load(response)


def _xq_night_quotes(codes: list[str]) -> dict[str, dict]:
    """雪球批量报价（备用）。雪球接口经常返回 400，仅作兜底。"""
    if not codes:
        return {}
    syms = [_us_symbol(c) for c in codes]
    url = (
        "https://stock.xueqiu.com/v5/stock/batch/quote.json"
        f"?symbol={urllib.parse.quote(','.join(syms))}&extend=detail"
    )
    try:
        items = (_xq_json(url).get("data") or {}).get("items") or []
    except Exception:
        return {}
    out: dict[str, dict] = {}
    for it in items:
        q = it.get("quote") or {}
        sym = str(q.get("symbol", "")).lstrip(".").lower()
        if not sym:
            continue
        out["us" + sym] = q
    return out


def _fetch_us_quotes(codes: list[str]) -> dict[str, Quote]:
    """美股实时行情（新浪 gb_<symbol>，一次批量）。

    字段：0名称 1现价 2涨跌幅 3时间 4涨跌额 5开盘 6最高 7最低 8/9 52周高低 10成交量

    23/5 隔夜时段使用新浪夜盘字段。
    """
    symbols = [c[2:].lower() for c in codes]
    url = "https://hq.sinajs.cn/list=" + ",".join("gb_" + s for s in symbols)
    try:
        raw = _fetch(url, headers=US_HEADERS)
    except Exception:
        return {}
    results: dict[str, Quote] = {}
    for line in raw.splitlines():
        line = line.strip()
        if not line.startswith("var hq_str_gb_"):
            continue
        try:
            symbol, body = line.split("=", 1)
        except ValueError:
            continue
        symbol = symbol.replace("var hq_str_gb_", "").strip().lower()
        fields = body.strip().strip('";').split(",")
        if len(fields) < 8 or _f(fields[1]) <= 0:
            continue  # 空数据（代码不存在或停牌）
        price, change = _f(fields[1]), _f(fields[4])
        pct = _f(fields[2])
        if change == 0 and pct == 0 and len(fields) > 26:
            # 部分美指（如 SOX）新浪不给涨跌字段，用第 27 位昨收自行计算
            prev = _f(fields[26])
            if prev > 0 and price > 0:
                change = price - prev
                pct = change / prev * 100.0
        results["us" + symbol] = Quote(
            code="us" + symbol,
            name=fields[0],
            price=price,
            prev_close=price - change,
            open=_f(fields[5]),
            high=_f(fields[6]),
            low=_f(fields[7]),
            change=change,
            change_pct=pct,
            volume=_f(fields[10]) if len(fields) > 10 else 0.0,
            amount=0.0,
            time=re.sub(r"\D", "", fields[3])[:14] if len(fields) > 3 else "",
        )
        _apply_us_night(fields, results["us" + symbol])
    return results


def _us_ts(text: str) -> _dt.datetime | None:
    """接口日期无年份。用同一个闰年比较邻近的两个交易时段。"""
    try:
        return _dt.datetime.strptime("2000 " + text.strip().removesuffix(" EST").removesuffix(" EDT"),
                                     "%Y %b %d %I:%M%p")
    except ValueError:
        return None


def _apply_us_night(fields: list[str], q: Quote) -> None:
    """新浪下标 21/22/23 分别是夜盘价、涨跌幅、涨跌额。

    仅当夜盘成交时间（第 24 位）晚于常规收盘时间（第 25 位）时才覆盖。
    """
    if len(fields) < 26:
        return
    night_px = _f(fields[21])
    if night_px <= 0:
        return
    night, regular = _us_ts(fields[24]), _us_ts(fields[25])
    if not night or not regular:
        return
    # 跨年取最近的时间差，避免 12 月旧报价覆盖 1 月新报价。
    elapsed = (night - regular) % _dt.timedelta(days=366)
    if not _dt.timedelta(0) < elapsed < _dt.timedelta(days=183):
        return
    prev = (_f(fields[35]) if len(fields) > 35 else 0) or q.price
    if prev <= 0:
        return
    change = night_px - prev
    q.price = night_px
    q.prev_close = prev
    q.change = change
    q.change_pct = change / prev * 100
    q.overnight = True


def _fetch_us_kline(code: str, period: str, count: int) -> list[list]:
    """美股日/周/月K（雪球），返回 [date, open, close, high, low, volume]。"""
    url = (
        "https://stock.xueqiu.com/v5/stock/chart/kline.json"
        f"?symbol={urllib.parse.quote(_us_symbol(code))}"
        f"&begin={int(time.time() * 1000)}&period={period}&type=before"
        f"&count=-{int(count)}&indicator=kline"
    )
    node = _xq_json(url).get("data") or {}
    data: list[list] = []
    for row in node.get("item") or []:
        # [timestamp, volume, open, high, low, close, ...]
        if len(row) < 6:
            continue
        day = _dt.datetime.fromtimestamp(row[0] / 1000).strftime("%Y-%m-%d")
        data.append(
            [day, float(row[2]), float(row[5]), float(row[3]), float(row[4]), _f(row[1])]
        )
    return data


def _fetch_us_minute(code: str) -> tuple[str, list[list]]:
    """美股当日分时（雪球），返回 (日期, [[时间HHMM, 价格, 成交量, 成交额, 均价], ...])。"""
    url = (
        "https://stock.xueqiu.com/v5/stock/chart/minute.json"
        f"?symbol={urllib.parse.quote(_us_symbol(code))}&period=1d"
    )
    node = _xq_json(url).get("data") or {}
    rows: list[list] = []
    date = ""
    for item in node.get("items") or []:
        stamp = _dt.datetime.fromtimestamp(item.get("timestamp", 0) / 1000)
        date = stamp.strftime("%Y-%m-%d")
        rows.append(
            [
                stamp.strftime("%H%M"),
                _f(item.get("current")),
                _f(item.get("volume")),
                _f(item.get("amount")),
                _f(item.get("avg_price")),
            ]
        )
    return date, rows


def _is_hf(code: str) -> bool:
    return code.lower().startswith("hf")


def _is_gds(code: str) -> bool:
    return code.lower().startswith("gds")


def _fetch_ext_quotes(codes: list[str]) -> dict[str, Quote]:
    """新浪外盘期货(hf_) / 上金所现货(gds_) 批量行情。

    字段：0现价 2买 3卖 4最高 5最低 6时间 7昨结/昨收 8开盘 9成交量 12日期 13名称
    """
    def _tag(c: str) -> str:
        prefix = "gds" if c.startswith("gds") else "hf"
        return prefix + "_" + c[len(prefix):].upper()

    tags = [_tag(c) for c in codes]
    tag_to_code = {_tag(c): c for c in codes}
    url = "https://hq.sinajs.cn/list=" + ",".join(tags)
    try:
        raw = _fetch(url, headers=US_HEADERS)
    except Exception:
        return {}
    results: dict[str, Quote] = {}
    for line in raw.splitlines():
        line = line.strip()
        if not line.startswith("var hq_str_") or "=" not in line:
            continue
        head, body = line.split("=", 1)
        tag = head.replace("var hq_str_", "").strip()
        code = tag_to_code.get(tag)
        if not code:
            continue
        fields = body.strip().strip('";').split(",")
        if len(fields) < 14 or _f(fields[0]) <= 0:
            continue
        price, prev = _f(fields[0]), _f(fields[7])
        change = price - prev
        pct = change / prev * 100.0 if prev > 0 else 0.0
        results[code] = Quote(
            code=code,
            name=fields[13],
            price=price,
            prev_close=prev,
            open=_f(fields[8]),
            high=_f(fields[4]),
            low=_f(fields[5]),
            change=change,
            change_pct=pct,
            volume=_f(fields[9]),
            amount=0.0,
            time=re.sub(r"\D", "", fields[12] + " " + fields[6])[:14],
        )
    return results


def _fetch_hf_kline(code: str, period: str, count: int) -> list[list]:
    """外盘期货日K（新浪 GlobalFuturesDailyKLine），返回 [date, open, close, high, low, volume]。"""
    sym = code[2:].upper()
    url = (
        "https://stock2.finance.sina.com.cn/futures/api/jsonp.php"
        f"/var%20_{sym}/GlobalFuturesService.getGlobalFuturesDailyKLine?symbol={sym}"
    )
    try:
        text = _fetch(url, "utf-8")
    except Exception:
        return []
    m = re.search(r"\((\[.*\])\)", text, re.S)
    if not m:
        return []
    try:
        arr = json.loads(m.group(1))
    except ValueError:
        return []
    data: list[list] = []
    for r in arr[-count:]:
        data.append(
            [
                r.get("date", ""),
                _f(r.get("open")),
                _f(r.get("close")),
                _f(r.get("high")),
                _f(r.get("low")),
                _f(r.get("volume")),
            ]
        )
    return data


def _fetch_hf_minute(code: str) -> tuple[str, list[list]]:
    """外盘期货当日分时（新浪 GlobalFuturesMinLine）。"""
    sym = code[2:].upper()
    url = (
        "https://stock2.finance.sina.com.cn/futures/api/jsonp.php"
        f"/var%20_{sym}/GlobalFuturesService.getGlobalFuturesMinLine?symbol={sym}"
    )
    try:
        text = _fetch(url, "utf-8")
    except Exception:
        return "", []
    m = re.search(r"\((\{.*\})\)", text, re.S)
    if not m:
        return "", []
    try:
        node = json.loads(m.group(1))
    except ValueError:
        return "", []
    rows = node.get("minLine_1d") or []
    out: list[list] = []
    date = ""
    for r in rows:
        if len(r) >= 6 and len(r[0]) == 5 and ":" in r[0]:
            date = r[5][:10]
            out.append([r[0].replace(":", ""), _f(r[1]), _f(r[2]), _f(r[3]), _f(r[4])])
        elif len(r) >= 10:
            date = r[0]
    return date, out


def _fetch_kr_quotes(codes: list[str]) -> dict[str, Quote]:
    """韩国（KRX）实时行情，Naver 接口支持批量拉取。"""
    stocks = [c[2:] for c in codes if c[2:].isdigit()]
    indices = [c[2:].upper() for c in codes if not c[2:].isdigit()]
    results: dict[str, Quote] = {}
    for kind, items in (("stock", stocks), ("index", indices)):
        if not items:
            continue
        url = (
            "https://polling.finance.naver.com/api/realtime/domestic/"
            f"{kind}/{','.join(items)}"
        )
        try:
            datas = json.loads(_fetch(url, "utf-8")).get("datas", [])
        except Exception:
            continue
        for d in datas:
            name = d.get("stockName", "")
            if kind == "index":
                # 指数用英文简称（KOSPI / KOSDAQ）更易读
                name = d.get("stockExchangeType", {}).get("nameEng") or name
            price = _f(d.get("closePriceRaw"))
            if price <= 0:
                continue
            change = _f(d.get("compareToPreviousClosePriceRaw"))
            q = Quote(
                code="kr" + d.get("itemCode", "").lower(),
                name=name,
                price=price,
                prev_close=price - change,
                open=_f(d.get("openPriceRaw")),
                high=_f(d.get("highPriceRaw")),
                low=_f(d.get("lowPriceRaw")),
                change=change,
                change_pct=_f(d.get("fluctuationsRatioRaw")),
                volume=_f(d.get("accumulatedTradingVolumeRaw")),
                amount=_f(d.get("accumulatedTradingValueRaw")) / 10000.0,  # 万元
                time=re.sub(r"\D", "", d.get("localTradedAt", ""))[:14],
            )
            results[q.code] = q
    return results


def fetch_quotes(codes: list[str], retries: int = 2, *, include_trend: bool = True) -> dict[str, Snapshot]:
    """批量拉取实时行情，返回 {code: Quote}。网络异常时按批次重试。"""
    codes = [c.strip().lower() for c in codes]
    kr_codes = [c for c in codes if _is_kr(c)]
    us_codes = [c for c in codes if _is_us(c)]
    ext_codes = [c for c in codes if _is_hf(c) or _is_gds(c)]
    results: dict[str, Snapshot] = {}
    if kr_codes:
        results.update(_fetch_kr_quotes(kr_codes))
    if us_codes:
        results.update(_fetch_us_quotes(us_codes))
    if ext_codes:
        results.update(_fetch_ext_quotes(ext_codes))
    todo = [c for c in codes if not _is_kr(c) and not _is_us(c) and not _is_hf(c) and not _is_gds(c)]
    if A_VOLUME in codes:
        # 两市放在同一批请求，兼容单独自选其中一个指数。
        todo = [*A_INDICES, *(c for c in todo if c != A_VOLUME and c not in A_INDICES)]
    for _ in range(retries):
        failed: list[str] = []
        for i in range(0, len(todo), 60):
            chunk = todo[i : i + 60]
            try:
                raw = _fetch("https://qt.gtimg.cn/q=" + ",".join(chunk))
            except Exception:
                failed.extend(chunk)
                continue
            for line in raw.replace(";", "\n").splitlines():
                line = line.strip()
                if not line.startswith("v_") or '="' not in line:
                    continue
                # 行前缀 v_<market><code> 是权威市场标识，如 v_sh000300（指数与股票代码段相同，不能用代码段反推）
                key = line[2:].split("=", 1)[0].strip()
                if not key:
                    continue
                fields = line.split('="', 1)[1].rstrip('";').split("~")
                if len(fields) < 40 or _f(fields[3]) <= 0:
                    continue
                q = Quote(
                    code=key,
                    name=fields[1],
                    price=_f(fields[3]),
                    prev_close=_f(fields[4]),
                    open=_f(fields[5]),
                    high=_f(fields[33]),
                    low=_f(fields[34]),
                    change=_f(fields[31]),
                    change_pct=_f(fields[32]),
                    volume=_f(fields[6]),
                    amount=_f(fields[37]),
                    time=fields[30],
                )
                results[q.code] = q
        todo = failed
        if not todo:
            break
    if A_VOLUME in codes:
        sh, sz = (results.get(c) for c in A_INDICES)
        if (sh and sz and sh.timestamp and sz.timestamp and sh.time[:8] == sz.time[:8]
                and min(sh.volume, sz.volume, sh.amount, sz.amount) > 0):
            volume = MarketVolume(sh, sz)
            if include_trend and volume.trend_key:
                try:
                    volume = replace(volume, trend=fetch_volume_trend(*volume.trend_key))
                except (OSError, ValueError, KeyError, TypeError, IndexError):
                    pass  # 同期数据失败时仍返回实时成交额。
            results[A_VOLUME] = volume
        for c in A_INDICES:
            if c not in codes:
                results.pop(c, None)
    return results


@lru_cache(maxsize=128)
def _us_tencent_code(code: str) -> str:
    """历史 K 线需要带交易所后缀的代码，如 usSOXX.OQ。"""
    raw = _fetch("https://qt.gtimg.cn/q=us" + code[2:].upper())
    fields = raw.split("~")
    if len(fields) < 4 or not re.fullmatch(r"[A-Za-z0-9.\-]+", fields[2]):
        raise ValueError("无腾讯美股代码")
    return "us" + fields[2]


def fetch_kline(code: str, period: str = "day", count: int = 320) -> list[list]:
    """日/周/月K 返回 [date, open, close, high, low, volume]，成交量汇总返回 [date, 手数]。"""
    if code == A_VOLUME:
        sh, sz = (_tencent_kline(c, period, count) for c in A_INDICES)
        return _combined_volume(sh, sz, 5)
    if _is_kr(code):
        return _fetch_kr_kline(code, period, count)
    if _is_us(code):
        try:
            rows = _tencent_kline(_us_tencent_code(code), period, count)
            if rows:
                return rows
        except (OSError, ValueError, KeyError, TypeError):
            pass
        return _fetch_us_kline(code, period, count)
    if _is_hf(code):
        return _fetch_hf_kline(code, period, count)
    if _is_gds(code):
        return []
    return _tencent_kline(code, period, count)


@lru_cache(maxsize=4)
def fetch_volume_trend(date: str, minute: str) -> VolumeTrend:
    """两市同一完整分钟的累计量。成功才缓存，行情日期自然跳过休市日。"""
    histories = []
    for code in A_INDICES:
        url = f"https://web.ifzq.gtimg.cn/appstock/app/day/query?code={code}"
        node = json.loads(_fetch(url, "utf-8"))["data"][code]
        days = {day["date"]: day for day in node["data"] if re.fullmatch(r"\d{8}", day["date"])}
        # 分时源最后一行可能是下一分钟的未完成值。排除整分钟切换时的旧快照。
        stamp = node["qt"][code][30]
        if date not in days or stamp[:8] != date or stamp[8:12] < minute:
            raise ValueError("分时数据尚未更新到目标分钟")
        previous = max((d for d in days if d < date), default="")
        histories.append((previous, days))

    (prev_sh, sh), (prev_sz, sz) = histories
    if not prev_sh or prev_sh != prev_sz:
        raise ValueError("两市上一交易日缺失或不一致")

    def totals(day):
        left, right = (_minute_rows(code, days[day]) for code, days in zip(A_INDICES, (sh, sz)))
        volumes = dict(_combined_volume(left, right, 2))
        amounts = dict(_combined_volume(left, right, 3))
        if minute not in volumes:
            raise ValueError("缺少同期成交量")
        return volumes, amounts.get(minute)

    current, amount = totals(date)
    previous, prior_amount = totals(prev_sh)
    rows = [(t, current[t], previous.get(t)) for t in sorted(current) if t <= minute]
    delta = (amount - prior_amount) / 1e8 if amount and prior_amount else None
    return VolumeTrend(date, prev_sh, rows, delta)


def _tencent_kline(code: str, period: str, count: int) -> list[list]:
    endpoint = "usfqkline" if _is_us(code) else "fqkline"
    url = (
        f"https://web.ifzq.gtimg.cn/appstock/app/{endpoint}/get"
        f"?param={code},{period},,,{count},qfq"
    )
    node = json.loads(_fetch(url))["data"][code]
    keys = _PERIOD_KEYS.get(period, _PERIOD_KEYS["day"])
    rows = node.get(keys[0]) or node.get(keys[1]) or []
    data = []
    for r in rows:
        if not isinstance(r, list) or len(r) < 5:
            continue
        prices = [_f(n) for n in r[1:5]]
        if min(prices) > 0:
            data.append([r[0], *prices, _f(r[5]) if len(r) > 5 else 0])
    # 前复权接口有时把 ETF 当日蜡烛舍入到两位小数。同日快照保留三位。
    if data and period == "day" and decimals(code) == 3:
        qt = (node.get("qt") or {}).get(code) or []
        if len(qt) > 34 and str(qt[30])[:8] == data[-1][0].replace("-", ""):
            prices = [_f(qt[i]) for i in (5, 3, 33, 34)]
            if min(prices) > 0:
                data[-1][1:5] = prices
    return data


def fetch_minute(code: str) -> tuple[str, list[list]]:
    """返回日期与分时数据。普通行是 [HHMM, 价格, 量, 额, 均价]，成交量汇总行是 [HHMM, 累计手数]。"""
    if code == A_VOLUME:
        (date, sh), (other, sz) = (_tencent_minute(c) for c in A_INDICES)
        if not date or date != other:
            return "", []
        return date, _combined_volume(sh, sz, 2)
    if _is_kr(code):
        return _fetch_kr_minute(code)
    if _is_us(code):
        try:
            date, rows = _tencent_minute("us" + _us_symbol(code))
            if rows:
                return date, rows
        except (OSError, ValueError, KeyError, TypeError):
            pass
        return _fetch_us_minute(code)
    if _is_hf(code):
        return _fetch_hf_minute(code)
    if _is_gds(code):
        return "", []
    return _tencent_minute(code)


def _combined_volume(sh: list[list], sz: list[list], col: int) -> list[list]:
    """仅叠加同一时点的有效量，返回 [时间, 手数]。分时源已是当日累计值。"""
    by_time = {r[0]: r[col] for r in sz if r[col] > 0}
    return [[r[0], r[col] + by_time[r[0]]] for r in sh if r[0] in by_time and r[col] > 0]


def _tencent_minute(code: str) -> tuple[str, list[list]]:
    endpoint = "UsMinute" if _is_us(code) else "minute"
    url = f"https://web.ifzq.gtimg.cn/appstock/app/{endpoint}/query?code={code}"
    node = json.loads(_fetch(url))["data"][code]["data"]
    return node.get("date", ""), _minute_rows(code, node)


def _minute_rows(code: str, node: dict) -> list[list]:
    rows: list[list] = []
    # 指数的成交额/成交量无法换算成指数点位。美股接口也不提供成交额。
    per_share = not code.startswith(("us", "sh000", "sz399", "bj899"))
    for r in node.get("data", []):
        fields = r.split() if isinstance(r, str) else r
        if not isinstance(fields, list) or len(fields) < 3:
            continue
        stamp = str(fields[0])
        price, vol = _f(fields[1]), _f(fields[2])
        if not re.fullmatch(r"(?:[01]\d|2[0-3])[0-5]\d", stamp) or price <= 0:
            continue
        amt = _f(fields[3]) if len(fields) > 3 else 0.0
        # 每行已经是累计量（手）和累计额（元），每手 100 股。
        avg = amt / (vol * 100) if per_share and vol > 0 and amt > 0 else 0.0
        rows.append([stamp, price, vol, amt, avg])
    return rows


def _fetch_kr_kline(code: str, period: str, count: int) -> list[list]:
    """韩国日/周/月K（Naver fchart），返回 [date, open, close, high, low, volume]。"""
    url = (
        "https://fchart.stock.naver.com/sise.nhn"
        f"?symbol={code[2:].upper()}&timeframe={period}&count={count}&requestType=0"
    )
    text = _fetch(url, "euc-kr")
    data: list[list] = []
    for m in re.finditer(r'<item data="([^"]+)"', text):
        parts = m.group(1).split("|")
        if len(parts) < 6:
            continue
        d, open_, high, low, close, vol = parts[:6]
        data.append(
            [
                f"{d[:4]}-{d[4:6]}-{d[6:]}",
                float(open_),
                float(close),
                float(high),
                float(low),
                float(vol),
            ]
        )
    return data


def _fetch_kr_minute(code: str) -> tuple[str, list[list]]:
    """韩国当日分时（Naver），返回 (日期, [[时间HHMM, 价格, 成交量, 成交额, 均价], ...])。"""
    symbol = code[2:].upper()
    kind = "index" if symbol.isalpha() else "item"
    today = _dt.datetime.now().strftime("%Y%m%d")
    url = (
        f"https://api.stock.naver.com/chart/domestic/{kind}/{symbol}/minute"
        f"?startDateTime={today}0900&endDateTime={today}1530"
    )
    rows: list[list] = []
    cum_amt = cum_vol = 0.0
    for r in json.loads(_fetch(url, "utf-8")):
        price = _f(r.get("currentPrice"))
        vol = _f(r.get("accumulatedTradingVolume"))  # 该分钟成交量
        amt = price * vol
        cum_vol += vol
        cum_amt += amt
        rows.append(
            [r.get("localDateTime", "")[8:12], price, vol, amt, cum_amt / cum_vol if cum_vol else 0.0]
        )
    return today, rows


def now_str() -> str:
    return _dt.datetime.now().strftime("%H:%M:%S")


def _f(v: str) -> float:
    try:
        n = float(v)
        return n if math.isfinite(n) else 0.0
    except (TypeError, ValueError):
        return 0.0
