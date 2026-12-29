"""自选股列表按添加顺序持久化，写入成功后才更新内存。"""
from __future__ import annotations

import json
import os
import re
from datetime import datetime
from pathlib import Path
from tempfile import NamedTemporaryFile

from data_api import A_VOLUME


def supermind_codes(text: str) -> list[str]:
    """只接受官方研究环境查询脚本输出的「我的自选」快照，保留市场和顺序。"""
    try:
        data = json.loads(text.lstrip("\ufeff"))
    except (ValueError, RecursionError) as exc:
        raise ValueError("请粘贴完整的 SuperMind 查询结果（JSON）") from exc
    if (not isinstance(data, dict) or data.get("source") != "SuperMind"
            or data.get("group") != "我的自选"):
        raise ValueError("仅可导入 SuperMind 的“我的自选”板块")
    symbols = data.get("symbols")
    if not isinstance(symbols, list) or not symbols:
        raise ValueError("未获得有效自选，已保留原列表")

    codes = []
    for i, raw in enumerate(symbols, 1):
        symbol = raw.strip().upper() if isinstance(raw, str) else ""
        match = re.fullmatch(r"([0-9]{6})\.(SH|SZ|BJ)", symbol)
        if match:
            code = match[2].lower() + match[1]
        elif re.fullmatch(r"[A-Z][A-Z0-9.-]{0,9}\.US", symbol):
            code = "us" + symbol[:-3].lower()
        elif re.fullmatch(r"(?:[0-9]{6}|KOSPI|KOSDAQ)\.KR", symbol):
            code = "kr" + symbol[:-3].lower()
        else:
            raise ValueError(f"第 {i} 项代码或市场不受支持，未替换任何自选")
        codes.append(code)
    return list(dict.fromkeys(codes))


def save_json(path: str, data: dict) -> None:
    """同目录写完临时文件后原子替换，避免中断时留下半份配置。"""
    file = NamedTemporaryFile("w", encoding="utf-8", dir=Path(path).parent, delete=False)
    try:
        with file:
            json.dump(data, file, ensure_ascii=False, indent=2)
        os.replace(file.name, path)
    finally:
        Path(file.name).unlink(missing_ok=True)


class Watchlist:
    def __init__(self, path: str | None = None):
        self.path = path or str(Path(__file__).with_name("watchlist.json"))
        self.codes: list[str] = []
        self.load()

    def load(self) -> None:
        self.error = ""
        try:
            with open(self.path, "r", encoding="utf-8-sig") as f:
                data = json.load(f)
            if not isinstance(data, dict) or not isinstance(data.get("codes"), list):
                raise ValueError("缺少自选代码列表")
            self.codes = list(dict.fromkeys(c.strip().lower() for c in data["codes"]
                                            if isinstance(c, str) and c.strip()))
        except FileNotFoundError:
            self.codes = []
        except (OSError, ValueError):
            self.error = "无法读取 watchlist.json，已暂停写入以保护原文件"

    def save(self, codes: list[str] | None = None) -> None:
        if self.error:
            raise OSError(self.error)
        new_codes = self.codes if codes is None else codes
        save_json(self.path, {"codes": new_codes})
        self.codes = new_codes

    def add(self, code: str) -> bool:
        if code in self.codes:
            return False
        self.save([*self.codes, code])
        return True

    def import_supermind(self, text: str) -> bool:
        codes = supermind_codes(text)
        if A_VOLUME in self.codes:
            codes.append(A_VOLUME)  # 本地汇总项不属于同花顺账号自选
        if codes == self.codes:
            return False
        if self.error:
            raise OSError(self.error)
        if self.codes:
            folder = Path(os.environ.get("LOCALAPPDATA") or Path.home()) / "StockFloat" / "backups"
            folder.mkdir(parents=True, exist_ok=True)
            stamp = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
            save_json(folder / f"watchlist-before-ths-{stamp}.json", {"codes": self.codes})
        self.save(codes)
        return True

    def remove(self, code: str) -> None:
        if code in self.codes:
            self.save([c for c in self.codes if c != code])

    def __len__(self) -> int:
        return len(self.codes)
