#!/usr/bin/env python3
"""
Episode 02 Verification Script:
《02 指数是什么？从标普 500 到纳指 100》
Verifies all hypothetical market-slicing calculations (Section II) and
Self-Test Exercise 2 arithmetic.
"""

from dataclasses import dataclass
from typing import List


@dataclass
class Stock:
    code: str
    name: str
    domicile: str  # "US" or "Non-US ADR"
    exchange: str  # "Nasdaq" or "NYSE"
    sector: str
    market_cap: float  # in 亿美元 (100M USD)
    gaap_profitable: bool


def print_basket_summary(title: str, basket: List[Stock], us_total_cap: float, all_total_cap: float):
    cap = sum(s.market_cap for s in basket)
    tech_cap = sum(s.market_cap for s in basket if s.sector in ("科技", "半导体"))
    fin_cap = sum(s.market_cap for s in basket if s.sector == "金融")
    unprof_cap = sum(s.market_cap for s in basket if not s.gaap_profitable)
    codes = ", ".join(s.code for s in basket)
    print(f"=== {title} ===")
    print(f"  入选数量: {len(basket)} 家 ({codes})")
    print(f"  覆盖市值: {cap:,.0f} 亿美元")
    print(f"  占美国本土总市值 ({us_total_cap:,.0f} 亿) 比例: {cap / us_total_cap * 100:.2f}%")
    print(f"  占全部挂牌总市值 ({all_total_cap:,.0f} 亿) 比例: {cap / all_total_cap * 100:.2f}%")
    print(f"  科技/半导体占比: {tech_cap / cap * 100:.2f}% ({tech_cap:,.0f} 亿)")
    print(f"  金融占比: {fin_cap / cap * 100:.2f}% ({fin_cap:,.0f} 亿)")
    print(f"  亏损公司市值占比: {unprof_cap / cap * 100:.2f}% ({unprof_cap:,.0f} 亿)")
    print()


def main():
    # ==========================================
    # Section II: 10-Stock Hypothetical Micro-Market
    # Unit: 亿美元 (100M USD), Total = 10,000 亿美元
    # Each filter rule (domicile, exchange, sector, market cap, profitability)
    # is cleanly triggered by a distinct stock.
    # ==========================================
    stocks = [
        Stock("公司 1", "本土科技龙头甲", "US", "Nasdaq", "科技", 3000, True),
        Stock("公司 2", "本土科技龙头乙", "US", "Nasdaq", "科技", 2200, True),
        Stock("公司 3", "本土消费巨头", "US", "NYSE", "必需消费", 1400, True),
        Stock("公司 4", "本土金融集团", "US", "Nasdaq", "金融", 1100, True),
        Stock("公司 5", "欧洲芯片 ADR", "Non-US ADR", "Nasdaq", "半导体", 700, True),
        Stock("公司 6", "本土工业中盘", "US", "NYSE", "工业", 600, True),
        Stock("公司 7", "本土成长软件", "US", "Nasdaq", "科技", 400, False),
        Stock("公司 8", "本土制造小盘", "US", "NYSE", "工业", 300, True),
        Stock("公司 9", "本土创新药小盘", "US", "Nasdaq", "医疗健康", 200, False),
        Stock("公司 10", "本土零售微盘", "US", "NYSE", "可选消费", 100, False),
    ]

    all_total_cap = sum(s.market_cap for s in stocks)
    us_stocks = [s for s in stocks if s.domicile == "US"]
    us_total_cap = sum(s.market_cap for s in us_stocks)

    assert all_total_cap == 10000, f"Expected 10000, got {all_total_cap}"
    assert us_total_cap == 9300, f"Expected 9300, got {us_total_cap}"

    print(f"微型市场全部 10 家总市值: {all_total_cap:,.0f} 亿美元")
    print(f"美国本土 9 家总市值: {us_total_cap:,.0f} 亿美元 (剔除公司 5 欧洲 ADR 700 亿)\n")

    # Rule A: Simulated US Total Market (US domicile, all caps)
    rule_a = us_stocks
    print_basket_summary("规则 A：模拟全市场（美国本土全覆盖）", rule_a, us_total_cap, all_total_cap)

    # Rule B: Simulated S&P 500-style Large Cap (US domicile, market cap >= 1,000, profitable)
    rule_b = [s for s in us_stocks if s.market_cap >= 1000 and s.gaap_profitable]
    print_basket_summary("规则 B：模拟标普大盘（本土 + 市值 >= 1,000 亿 + 盈利）", rule_b, us_total_cap, all_total_cap)

    # Rule C: Simulated Nasdaq-100-style (Nasdaq-listed + Non-financial + ADR allowed + Top 3 by cap)
    nasdaq_non_fin = sorted(
        [s for s in stocks if s.exchange == "Nasdaq" and s.sector != "金融"],
        key=lambda x: x.market_cap,
        reverse=True,
    )
    rule_c = nasdaq_non_fin[:3]
    print_basket_summary("规则 C：模拟纳指非金融龙头（仅 Nasdaq + 非金融 + 允许 ADR + 市值前 3）", rule_c, us_total_cap, all_total_cap)

    # Rule D1: Simulated Russell 2000-style Small Cap (US domicile, bottom 3 by market cap, no profit screen)
    us_sorted_asc = sorted(us_stocks, key=lambda x: x.market_cap)
    rule_d1 = sorted(us_sorted_asc[:3], key=lambda x: x.market_cap, reverse=True)
    print_basket_summary("规则 D1：模拟机械小盘（本土市值后 3 名，无盈利门槛）", rule_d1, us_total_cap, all_total_cap)

    # Rule D2: Simulated S&P 600-style Profitable Small Cap (US domicile, bottom 3 by market cap + profitable)
    rule_d2 = [s for s in rule_d1 if s.gaap_profitable]
    print_basket_summary("规则 D2：模拟盈利小盘（本土市值后 3 名 + 必须盈利）", rule_d2, us_total_cap, all_total_cap)

    # Weight check inside Rule A (Total Market): Large cap (top 4) vs Mid cap (2) vs Small/Micro cap (3)
    large_cap_in_us = sum(s.market_cap for s in rule_b)
    mid_cap_in_us = sum(s.market_cap for s in us_stocks if s.code in ("公司 6", "公司 7"))
    small_cap_in_us = sum(s.market_cap for s in rule_d1)
    assert large_cap_in_us + mid_cap_in_us + small_cap_in_us == us_total_cap
    print(f"本土全市场市值分层占比: 大盘(4家, {large_cap_in_us:.0f}亿) {large_cap_in_us/us_total_cap*100:.2f}%, "
          f"中盘(2家, {mid_cap_in_us:.0f}亿) {mid_cap_in_us/us_total_cap*100:.2f}%, "
          f"小微盘(3家, {small_cap_in_us:.0f}亿) {small_cap_in_us/us_total_cap*100:.2f}%\n")

    # ==========================================
    # Self-Test Exercise 2: 6-Stock Hypothetical Market
    # Each stock tests an independent filter condition.
    # ==========================================
    ex_stocks = [
        Stock("甲", "软件巨头", "US", "Nasdaq", "科技", 1200, True),
        Stock("乙", "商业银行", "US", "Nasdaq", "金融", 900, True),
        Stock("丙", "海外芯片 ADR", "Non-US ADR", "Nasdaq", "半导体", 600, True),
        Stock("丁", "连锁医疗", "US", "NYSE", "医疗健康", 500, True),
        Stock("戊", "云安全新秀", "US", "Nasdaq", "科技", 400, False),
        Stock("己", "区域制造", "US", "NYSE", "工业", 200, True),
    ]
    ex_all_cap = sum(s.market_cap for s in ex_stocks)
    ex_us_cap = sum(s.market_cap for s in ex_stocks if s.domicile == "US")
    assert ex_all_cap == 3800
    assert ex_us_cap == 3200

    # Index X (S&P-like): US domicile + market cap >= 400 + GAAP profitable
    idx_x = [s for s in ex_stocks if s.domicile == "US" and s.market_cap >= 400 and s.gaap_profitable]
    # Index Y (Nasdaq-like): Nasdaq-listed + Non-financial + ADR allowed + no profit screen (top 3)
    idx_y = sorted(
        [s for s in ex_stocks if s.exchange == "Nasdaq" and s.sector != "金融"],
        key=lambda x: x.market_cap,
        reverse=True,
    )[:3]

    print("=== 自测题 2 验算（6 股虚构市场）===")
    print(f"全部 6 家总市值: {ex_all_cap} 亿; 本土 5 家总市值: {ex_us_cap} 亿")
    x_cap = sum(s.market_cap for s in idx_x)
    y_cap = sum(s.market_cap for s in idx_y)
    print(f"指数 X 入选: {[s.code for s in idx_x]}, 合计市值 {x_cap} 亿, 占本土总市值 {x_cap / ex_us_cap * 100:.2f}%")
    for s in idx_x:
        print(f"  {s.code} ({s.sector}): {s.market_cap / x_cap * 100:.2f}%")
    print(f"指数 Y 入选: {[s.code for s in idx_y]}, 合计市值 {y_cap} 亿, 占全部挂牌总市值 {y_cap / ex_all_cap * 100:.2f}%")
    for s in idx_y:
        print(f"  {s.code} ({s.sector}): {s.market_cap / y_cap * 100:.2f}%")
    y_tech_semi = sum(s.market_cap for s in idx_y if s.sector in ("科技", "半导体"))
    print(f"指数 Y 科技+半导体合计占比: {y_tech_semi / y_cap * 100:.2f}%")
    y_unprof = sum(s.market_cap for s in idx_y if not s.gaap_profitable)
    print(f"指数 Y 亏损公司占比: {y_unprof / y_cap * 100:.2f}%")
    print("\nALL ASSERTIONS PASSED!")


if __name__ == "__main__":
    main()
