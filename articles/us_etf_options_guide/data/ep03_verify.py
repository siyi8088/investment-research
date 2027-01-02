#!/usr/bin/env python3
"""
Episode 03 Verification Script:
《03 美股股票 ETF 有哪些类型？》
Verifies the 8-stock cross-category comparison (Section III) and
Self-Test Exercise 2 arithmetic.
"""

from dataclasses import dataclass
from typing import List, Dict


@dataclass
class Stock:
    code: str
    name: str
    sector: str          # GICS Sector
    sub_industry: str    # Sub-industry
    market_cap: float    # 亿美元
    div_yield: float     # 股息率 (%)
    is_ai_theme: bool    # 是否纳入 AI 与机器人主题


def analyze_etf(title: str, stocks: List[Stock], equal_weight: bool = False, shock_map: Dict[str, float] = None):
    shock_map = shock_map or {}
    if equal_weight:
        weights = {s.code: 1.0 / len(stocks) for s in stocks}
        total_cap = sum(s.market_cap for s in stocks)
    else:
        total_cap = sum(s.market_cap for s in stocks)
        weights = {s.code: s.market_cap / total_cap for s in stocks}

    c1_w = weights.get("公司 1", 0.0)
    semi_w = sum(weights[s.code] for s in stocks if s.sub_industry == "半导体")
    port_ret = sum(weights[s.code] * shock_map.get(s.code, 0.0) for s in stocks)

    print(f"=== {title} ===")
    print(f"  成分股 ({len(stocks)} 家): {', '.join(s.code for s in stocks)}")
    print(f"  篮子总市值基数: {total_cap:,.0f} 亿美元")
    print(f"  公司 1 (芯片龙头) 权重: {c1_w * 100:.2f}%")
    print(f"  半导体子行业合计权重: {semi_w * 100:.2f}%")
    print(f"  情景冲击后组合回报: {port_ret * 100:+.2f}% (下跌 {abs(port_ret) * 100:.2f}%)")
    for s in stocks:
        print(f"    - {s.code} ({s.sector}/{s.sub_industry}): {weights[s.code] * 100:.2f}%")
    print()


def main():
    # ==========================================
    # Section III: 8-Stock Hypothetical Market (Total = 10,000 亿美元)
    # ==========================================
    stocks = [
        Stock("公司 1", "先进芯片龙头", "信息技术", "半导体", 3000, 0.1, True),
        Stock("公司 2", "云计算巨头", "信息技术", "软件", 2200, 0.5, True),
        Stock("公司 3", "成熟制程芯片", "信息技术", "半导体", 800, 3.2, False),
        Stock("公司 4", "工业机器人龙头", "工业", "自动化设备", 600, 0.8, True),
        Stock("公司 5", "大型商业银行", "金融", "银行", 1200, 3.5, False),
        Stock("公司 6", "日用消费巨头", "必需消费", "家居与个护", 1000, 3.8, False),
        Stock("公司 7", "大型制药企业", "医疗健康", "制药", 700, 3.0, False),
        Stock("公司 8", "区域电力公司", "公用事业", "电力", 500, 4.2, False),
    ]

    total_cap = sum(s.market_cap for s in stocks)
    assert total_cap == 10000, f"Expected 10000, got {total_cap}"
    print(f"8 股虚构市场总市值: {total_cap:,.0f} 亿美元\n")

    # Shock scenario: Semiconductor sub-industry (公司 1 & 公司 3) drops 30.0%, others 0%
    shock = {"公司 1": -0.30, "公司 3": -0.30}

    # 1. 宽基型（8 股市值加权）
    analyze_etf("1. 宽基型（全市场市值加权）", stocks, equal_weight=False, shock_map=shock)

    # 2. 一级行业型（GICS 信息技术：公司 1、2、3）
    it_sector = [s for s in stocks if s.sector == "信息技术"]
    analyze_etf("2. 一级行业型（信息技术板块）", it_sector, equal_weight=False, shock_map=shock)

    # 3. 细分产业型（半导体子行业：公司 1、3）
    semi_sub = [s for s in stocks if s.sub_industry == "半导体"]
    analyze_etf("3. 细分产业型（纯半导体产业链）", semi_sub, equal_weight=False, shock_map=shock)

    # 4. 风格型（高股息红利，股息率 >= 3.0%：公司 3、5、6、7、8）
    div_style = [s for s in stocks if s.div_yield >= 3.0]
    analyze_etf("4. 风格型（高股息红利，股息率 >= 3.0%）", div_style, equal_weight=False, shock_map=shock)

    # 5. 主题型（AI 与机器人跨行业主题：公司 1、2、4）
    ai_theme = [s for s in stocks if s.is_ai_theme]
    analyze_etf("5. 主题型（AI 与机器人跨行业主题）", ai_theme, equal_weight=False, shock_map=shock)

    # 6. 策略型（全市场等权重：8 家各 12.50%）
    analyze_etf("6. 策略型（全市场等权重）", stocks, equal_weight=True, shock_map=shock)

    # ==========================================
    # Self-Test Exercise 2: 5-Stock Comparison (Market-Cap vs Equal-Weight vs Sector)
    # ==========================================
    ex_stocks = [
        ("A", "信息技术", 4000),
        ("B", "信息技术", 2000),
        ("C", "金融", 2000),
        ("D", "医疗健康", 1000),
        ("E", "工业", 1000),
    ]
    ex_total = sum(x[2] for x in ex_stocks)
    assert ex_total == 10000

    # Scenario: IT sector (A & B) drops 20%, others rise 5%
    ex_shock = {"A": -0.20, "B": -0.20, "C": 0.05, "D": 0.05, "E": 0.05}

    # (1) Broad Market Cap-Weighted
    ret_cap = sum((cap / ex_total) * ex_shock[c] for c, _, cap in ex_stocks)
    # (2) Strategy: Equal-Weight (20% each)
    ret_eq = sum((1 / len(ex_stocks)) * ex_shock[c] for c, _, _ in ex_stocks)
    # (3) Sector: IT only (A & B, total 6000)
    it_only = [(c, cap) for c, sec, cap in ex_stocks if sec == "信息技术"]
    it_tot = sum(cap for _, cap in it_only)
    ret_it = sum((cap / it_tot) * ex_shock[c] for c, cap in it_only)

    print("=== 自测题 2 验算（5 股虚构市场）===")
    print(f"  总市值: {ex_total:,.0f} 亿美元 (IT 合计 {it_tot:,.0f} 亿 = 60.00%)")
    print(f"  (1) 市值加权宽基回报: {ret_cap * 100:+.2f}%")
    print(f"  (2) 等权重策略回报: {ret_eq * 100:+.2f}%")
    print(f"  (3) 信息技术行业型回报: {ret_it * 100:+.2f}%")
    assert round(ret_cap * 100, 2) == -10.00
    assert round(ret_eq * 100, 2) == -5.00
    assert round(ret_it * 100, 2) == -20.00
    print("\nALL ASSERTIONS PASSED!")


if __name__ == "__main__":
    main()
