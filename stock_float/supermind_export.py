"""在同花顺 SuperMind 官方研究环境运行。只查询自选，不修改任何板块。"""
import json


def export_my_watchlist(sectors):
    matches = [row for row in sectors.to_dict("records") if row.get("name") == "我的自选"]
    if len(matches) != 1:
        raise ValueError("未找到唯一的“我的自选”板块，请确认登录的同花顺账号")
    symbols = matches[0].get("symbol")
    if hasattr(symbols, "tolist"):
        symbols = symbols.tolist()
    if isinstance(symbols, str):
        symbols = symbols.replace(",", " ").split()
    if not isinstance(symbols, (list, tuple)) or not symbols:
        raise ValueError("自选为空或平台返回格式发生变化")
    if not all(isinstance(s, str) and s.strip() for s in symbols):
        raise ValueError("自选代码格式异常")
    return json.dumps({"source": "SuperMind", "group": "我的自选",
                       "symbols": symbols}, ensure_ascii=False)


if __name__ == "__main__":
    from mindgo_api import custom_sector
    print(export_my_watchlist(custom_sector()))
