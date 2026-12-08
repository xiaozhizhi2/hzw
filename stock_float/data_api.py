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
- K线/分时（雪球，需先取 cookie）: https://stock.xueqiu.com/v5/stock/chart/{kline|minute}.json?symbol=<symbol>

外盘期货（代码以 hf 开头，如 hfNQ 纳斯达克100期货）/ 上金所现货（gds 开头，如 gdsAU9999）：
- 实时: https://hq.sinajs.cn/list=hf_<symbol> / gds_<symbol>
- 期货K线/分时: https://stock2.finance.sina.com.cn/futures/api/jsonp.php/.../GlobalFuturesService.get{GlobalFuturesDailyKLine|GlobalFuturesMinLine}?symbol=<symbol>
"""
from __future__ import annotations

import datetime as _dt
import http.cookiejar
import json
import re
import time
import urllib.parse
import urllib.request
from dataclasses import dataclass
from typing import Optional

HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

_PERIOD_KEYS = {
    "day": ("qfqday", "day"),
    "week": ("qfqweek", "week"),
    "month": ("qfqmonth", "month"),
}


@dataclass
class Quote:
    """行情快照（A股 / 韩国）。"""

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

    @property
    def is_up(self) -> bool:
        return self.change >= 0

    @property
    def short_name(self) -> str:
        """ETF 类名称只取 'ETF' 前部分，避免悬浮球/表格溢出。"""
        return self.name.split("ETF", 1)[0].strip() if "ETF" in self.name else self.name


def normalize_code(code: str) -> Optional[str]:
    """'600000' / 'sh600000' / 'kr005930' => 规范化代码；按代码段自动推导市场前缀。"""
    code = code.strip().lower()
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


def _fetch(url: str, encoding: str = "gbk") -> str:
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=10) as resp:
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
            opener.open("https://xueqiu.com/", timeout=10).read()
        except Exception:
            pass
        _xq_opener = opener
    return json.loads(_xq_opener.open(url, timeout=10).read().decode("utf-8", "ignore"))


def _xq_night_quotes(codes: list[str]) -> dict[str, dict]:
    """雪球批量报价，取出隔夜（夜盘）时段的价、涨跌幅。返回 {us<symbol>: {...}}。"""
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

    23/5 隔夜时段新浪价格不刷新，改用雪球 batch quote 的夜盘价覆盖。
    """
    symbols = [c[2:].lower() for c in codes]
    url = "https://hq.sinajs.cn/list=" + ",".join("gb_" + s for s in symbols)
    try:
        raw = urllib.request.urlopen(
            urllib.request.Request(url, headers=US_HEADERS), timeout=10
        ).read().decode("gbk", errors="ignore")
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
        symbol = symbol.replace("var hq_str_gb_", "").strip()
        fields = body.strip().strip(';").').split(",")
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
    _apply_us_night_session(results, codes)
    return results


def _apply_us_night_session(results: dict[str, Quote], codes: list[str]) -> None:
    """隔夜时段（23/5）新浪价格不刷新，用雪球夜盘价覆盖。"""
    night = _xq_night_quotes(codes)
    for key, q in results.items():
        nq = night.get(key)
        if not nq:
            continue
        px = _f(nq.get("current_night_session"))
        ts_night = _f(nq.get("timestamp_night_session"))
        ts_reg = _f(nq.get("timestamp"))
        if px <= 0 or ts_night <= ts_reg:
            continue  # 常规时段，夜盘数据是旧的
        prev = _f(nq.get("current")) or q.prev_close
        pct = _f(nq.get("percent_night_session"))
        change = px - prev if prev > 0 else 0.0
        if pct == 0 and prev > 0:
            pct = change / prev * 100.0
        results[key] = Quote(
            code=q.code,
            name=q.name,
            price=px,
            prev_close=prev,
            open=q.open,
            high=q.high,
            low=q.low,
            change=change,
            change_pct=pct,
            volume=q.volume,
            amount=q.amount,
            time=_dt.datetime.fromtimestamp(ts_night / 1000).strftime("%Y%m%d%H%M%S"),
        )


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
        raw = urllib.request.urlopen(
            urllib.request.Request(url, headers=US_HEADERS), timeout=10
        ).read().decode("gbk", errors="ignore")
    except Exception:
        return {}
    results: dict[str, Quote] = {}
    for line in raw.splitlines():
        line = line.strip()
        if not line.startswith("var hq_str_"):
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


def fetch_quotes(codes: list[str], retries: int = 2) -> dict[str, Quote]:
    """批量拉取实时行情，返回 {code: Quote}。网络异常时按批次重试。"""
    codes = [c.strip().lower() for c in codes]
    kr_codes = [c for c in codes if _is_kr(c)]
    us_codes = [c for c in codes if _is_us(c)]
    ext_codes = [c for c in codes if _is_hf(c) or _is_gds(c)]
    results: dict[str, Quote] = {}
    if kr_codes:
        results.update(_fetch_kr_quotes(kr_codes))
    if us_codes:
        results.update(_fetch_us_quotes(us_codes))
    if ext_codes:
        results.update(_fetch_ext_quotes(ext_codes))
    todo = [c for c in codes if not _is_kr(c) and not _is_us(c) and not _is_hf(c) and not _is_gds(c)]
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
                if not line.startswith("v_"):
                    continue
                # 行前缀 v_<market><code> 是权威市场标识，如 v_sh000300（指数与股票代码段相同，不能用代码段反推）
                key = line[2:].split("=", 1)[0].strip()
                if not key:
                    continue
                fields = line.split('="', 1)[1].rstrip('";').split("~")
                if len(fields) < 40:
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
    return results


def fetch_kline(code: str, period: str = "day", count: int = 320) -> list[list]:
    """日/周/月K，返回 [date, open, close, high, low, volume] 列表。"""
    if _is_kr(code):
        return _fetch_kr_kline(code, period, count)
    if _is_us(code):
        return _fetch_us_kline(code, period, count)
    if _is_hf(code):
        return _fetch_hf_kline(code, period, count)
    if _is_gds(code):
        return []
    url = (
        "https://web.ifzq.gtimg.cn/appstock/app/fqkline/get"
        f"?param={code},{period},,,{count},qfq"
    )
    payload = json.loads(_fetch(url))["data"]
    node = payload.get(code, {})
    keys = _PERIOD_KEYS.get(period, _PERIOD_KEYS["day"])
    rows = node.get(keys[0]) or node.get(keys[1]) or []
    data = []
    for r in rows:
        date, open_, close, high, low = r[0], r[1], r[2], r[3], r[4]
        vol = r[5] if len(r) > 5 else 0
        data.append([date, float(open_), float(close), float(high), float(low), float(vol)])
    return data


def fetch_minute(code: str) -> tuple[str, list[list]]:
    """当日分时，返回 (日期, [[时间HHMM, 价格, 成交量, 成交额, 均价], ...])。"""
    if _is_kr(code):
        return _fetch_kr_minute(code)
    if _is_us(code):
        return _fetch_us_minute(code)
    if _is_hf(code):
        return _fetch_hf_minute(code)
    if _is_gds(code):
        return "", []
    url = f"https://web.ifzq.gtimg.cn/appstock/app/minute/query?code={code}"
    node = json.loads(_fetch(url))["data"][code]["data"]
    date = node.get("date", "")
    rows: list[list] = []
    cum_amt = cum_vol = 0.0
    for r in node.get("data", []):
        # 腾讯分时: [时间, 价格, 成交量(手), 成交额(元)]
        price, vol = float(r[1]), float(r[2])
        amt = float(r[3])
        cum_vol += vol
        cum_amt += amt
        avg = cum_amt / cum_vol if cum_vol else 0.0
        rows.append([r[0], price, vol, amt, avg])
    return date, rows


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
        return float(v)
    except (TypeError, ValueError):
        return 0.0