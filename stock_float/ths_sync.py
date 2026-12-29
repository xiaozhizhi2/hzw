"""从同花顺 PC 客户端本地缓存同步自选股到悬浮球。

数据源：同花顺免费版登录后写入 <安装目录>/<账号目录>/SelfStockInfo.json。
合并规则：本地自选 + 同花顺自选取并集去重，双方都不删除，只增不减。
"""
from __future__ import annotations

import json
import os
from datetime import datetime
from pathlib import Path

import data_api

INSTALL_ROOTS = [
    r"C:\同花顺软件\同花顺",
    r"D:\同花顺软件\同花顺",
    r"C:\Program Files (x86)\同花顺\同花顺",
    r"D:\Program Files (x86)\同花顺\同花顺",
]


def selfstock_path() -> Path | None:
    """定位同花顺账号目录下的 SelfStockInfo.json，取最新修改的一份。"""
    best: Path | None = None
    for root in INSTALL_ROOTS:
        base = Path(root)
        if not base.is_dir():
            continue
        for f in base.glob("*/SelfStockInfo.json"):
            try:
                if best is None or f.stat().st_mtime > best.stat().st_mtime:
                    best = f
            except OSError:
                continue
    return best


def selfstock_mtime() -> float:
    path = selfstock_path()
    try:
        return path.stat().st_mtime if path else 0.0
    except OSError:
        return 0.0


def _convert(code: str, market: str) -> str | None:
    if code == "1A0001":
        return "sh000001"           # 上证指数
    if market == "48":
        return None                 # 同花顺板块指数，无可用行情
    if market == "171":
        return "us" + code.lower()  # 美股
    if market == "81":
        return "gds" + code.lower()  # 上金所现货
    if code.isdigit() and len(code) == 6:
        return data_api.normalize_code(code)
    return None


def read_ths_codes() -> tuple[list[str], int]:
    """返回 (同花顺自选代码列表, 跳过的板块指数数量)。"""
    path = selfstock_path()
    if not path:
        raise FileNotFoundError("未找到同花顺自选股文件，请先登录同花顺 PC 客户端")
    raw = json.loads(path.read_text(encoding="utf-8"))
    codes, skipped = [], 0
    for it in raw:
        code = _convert(str(it.get("C", "")), str(it.get("M", "")))
        if code:
            codes.append(code)
        else:
            skipped += 1
    return list(dict.fromkeys(codes)), skipped


def sync(watchlist) -> dict:
    """本地自选与同花顺自选合并去重，写回 watchlist。只增不减。"""
    ths, skipped = read_ths_codes()
    merged = list(dict.fromkeys([*watchlist.codes, *ths]))
    added = len(merged) - len(watchlist.codes)
    changed = added > 0
    if changed:
        if watchlist.codes:
            folder = Path(os.environ.get("LOCALAPPDATA") or Path.home()) / "StockFloat" / "backups"
            folder.mkdir(parents=True, exist_ok=True)
            stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
            (folder / f"watchlist-before-sync-{stamp}.json").write_text(
                json.dumps({"codes": watchlist.codes}, ensure_ascii=False, indent=2),
                encoding="utf-8")
        watchlist.save(merged)
    return {"changed": changed, "ths": len(ths), "skipped": skipped,
            "added": added, "total": len(merged)}
