#!/usr/bin/env python3
"""
Episode 04 Verification Script:
Verify all numerical calculations in 04_打开ETF产品页面_应该看什么.md
1. IVV official snapshot cross-check (As of Dec 31, 2026 & Dec 30, 2026)
2. Expense ratio static annual cost comparison ($100,000 position)
3. 30-Day SEC Yield formula illustrative example (Form N-1A)
4. Distribution Yield illusion example (special payout + price drop)
5. Self-test Exercise 2 (DEMO ETF NAV, premium/discount, fee waiver, yield distortion)
6. Self-test Exercise 4 (MIDQ ETF card cross-check)
"""

from decimal import Decimal, ROUND_HALF_UP


def r2(val: float) -> float:
    return float(Decimal(str(val)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def r4(val: float) -> float:
    return float(Decimal(str(val)).quantize(Decimal("0.0001"), rounding=ROUND_HALF_UP))


def main() -> None:
    print("=== 1. IVV Official Snapshot Cross-Check (Dec 31, 2026) ===")
    ivv_net_assets_dec31 = 859_302_000_000.0  # $859,302 M
    ivv_shares_dec31 = 1_183_300_000.0
    ivv_nav_calc = ivv_net_assets_dec31 / ivv_shares_dec31
    ivv_nav_official = 726.19
    ivv_close_official = 725.85
    ivv_diff = ivv_close_official - ivv_nav_official
    ivv_prem_disc = ivv_diff / ivv_nav_official

    print(f"IVV Calculated NAV (Dec 31, 2026): ${ivv_nav_calc:.6f} -> rounded ${r2(ivv_nav_calc):.2f}")
    print(f"IVV Official NAV: ${ivv_nav_official:.2f}, Close: ${ivv_close_official:.2f}")
    print(f"IVV Diff: ${ivv_diff:.2f}, Premium/Discount: {ivv_prem_disc * 100:.4f}% (~{ivv_prem_disc * 100:.2f}%)")
    assert r2(ivv_nav_calc) == ivv_nav_official, "IVV NAV mismatch!"
    assert round(ivv_diff, 2) == -0.34
    assert round(ivv_prem_disc * 100, 2) == -0.05

    # Dec 30 vs Dec 31 change
    ivv_net_assets_dec30 = 865_140_000_000.0  # $865,140 M
    ivv_shares_dec30 = 1_180_750_000.0
    ivv_nav_dec30_implied = ivv_net_assets_dec30 / ivv_shares_dec30
    net_asset_chg_b = (ivv_net_assets_dec31 - ivv_net_assets_dec30) / 1e8  # in 亿美元
    shares_chg_m = (ivv_shares_dec31 - ivv_shares_dec30) / 1e6  # in 百万份
    print(
        f"IVV Dec 30 implied NAV: ${ivv_nav_dec30_implied:.2f} | "
        f"1-day Net Assets change: {net_asset_chg_b:.2f} 亿美元 | "
        f"Shares change: +{shares_chg_m:.2f} 百万份"
    )
    assert round(net_asset_chg_b, 2) == -58.38
    assert round(shares_chg_m, 2) == 2.55

    print("\n=== 2. Expense Ratio Static Annual Drag ($100,000 Position) ===")
    principal = 100_000.0
    er_low = 0.0003   # 0.03%
    er_high = 0.0075  # 0.75%
    fee_low = principal * er_low
    fee_high = principal * er_high
    fee_diff = fee_high - fee_low
    fee_ratio = er_high / er_low
    print(f"0.03% static annual fee: ${fee_low:.2f}")
    print(f"0.75% static annual fee: ${fee_high:.2f}")
    print(f"Difference: ${fee_diff:.2f} ({fee_ratio:.0f}x)")
    assert abs(fee_low - 30.0) < 1e-9
    assert abs(fee_high - 750.0) < 1e-9
    assert abs(fee_diff - 720.0) < 1e-9
    assert abs(fee_ratio - 25.0) < 1e-9

    print("\n=== 3. 30-Day SEC Yield Illustrative Calculation (Form N-1A) ===")
    # Hypothetical fund over 30 days:
    # a = $1,200,000 earned dividends/interest
    # b = $200,000 accrued expenses (net of reimbursements)
    # c = 10,000,000 avg daily shares outstanding
    # d = $100.00 offering price / NAV on last day of 30-day period
    a = 1_200_000.0
    b = 200_000.0
    c = 10_000_000.0
    d = 100.0
    period_net_rate = (a - b) / (c * d)  # 0.001 = 0.10% per 30 days
    sec_yield = 2.0 * ((period_net_rate + 1.0) ** 6 - 1.0)
    print(f"30-day net income rate (a-b)/(c*d): {period_net_rate * 100:.4f}%")
    print(f"30-Day SEC Yield: {sec_yield * 100:.4f}% (~{sec_yield * 100:.2f}%)")
    assert abs(period_net_rate - 0.001) < 1e-12
    assert round(sec_yield * 100, 2) == 1.20

    # Negative 30-Day SEC Yield edge case: a = $50,000, b = $200,000
    a_neg = 50_000.0
    b_neg = 200_000.0
    period_neg = (a_neg - b_neg) / (c * d)
    sec_yield_neg = 2.0 * ((period_neg + 1.0) ** 6 - 1.0)
    print(f"Negative SEC Yield edge case: {sec_yield_neg * 100:.4f}% (~{sec_yield_neg * 100:.2f}%)")
    assert sec_yield_neg < 0

    print("\n=== 4. Distribution Yield Illusion Example ===")
    # Hypothetical ETF "YLDX":
    # Normal quarterly dividend = $0.30 (Q1, Q2, Q3)
    # Q4 includes $0.30 normal + $0.90 special capital gain / ROC = $1.20
    # Price drops from $100.00 to $80.00 at Q4 end
    q1, q2, q3, q4 = Decimal("0.30"), Decimal("0.30"), Decimal("0.30"), Decimal("1.20")
    nav_normal = Decimal("100.00")
    nav_drop = Decimal("80.00")
    trailing_12m_total = q1 + q2 + q3 + q4  # $2.10
    normal_annual_div = Decimal("0.30") * 4  # $1.20

    normal_yield_at_100 = normal_annual_div / nav_normal       # 1.20%
    normal_yield_at_80 = normal_annual_div / nav_drop          # 1.50%
    trailing_12m_at_80 = trailing_12m_total / nav_drop         # 2.625%
    dist_yield_q4_at_80 = (q4 * 4) / nav_drop                  # 6.00%

    print(f"Normal recurring payout yield @ $100: {normal_yield_at_100 * 100:.2f}%")
    print(f"Normal recurring payout yield @ $80:  {normal_yield_at_80 * 100:.2f}%")
    print(f"12m Trailing Yield @ $80 ($2.10/$80): {trailing_12m_at_80 * 100:.3f}% (ROUND_HALF_UP: {r2(trailing_12m_at_80 * 100):.2f}%)")
    print(f"Annualized latest Distribution Yield @ $80 ($1.20*4/$80): {dist_yield_q4_at_80 * 100:.2f}%")
    assert r2(normal_yield_at_100 * 100) == 1.20
    assert r2(normal_yield_at_80 * 100) == 1.50
    assert trailing_12m_at_80 * 100 == Decimal("2.625")
    assert r2(trailing_12m_at_80 * 100) == 2.63
    assert r2(dist_yield_q4_at_80 * 100) == 6.00

    print("\n=== 5. Self-Test Exercise 2 (DEMO ETF) ===")
    demo_assets = 15_000_000_000.0  # $150 亿美元 = $15B
    demo_shares = 250_000_000.0     # 2.50 亿份
    demo_nav = demo_assets / demo_shares  # $60.00
    demo_close = 60.24
    demo_prem_disc = (demo_close - demo_nav) / demo_nav  # +0.40%

    demo_gross_er = 0.0035
    demo_waiver = 0.0015
    demo_net_er = demo_gross_er - demo_waiver  # 0.20%
    demo_fee_now = 100_000.0 * demo_net_er     # $200
    demo_fee_after = 100_000.0 * demo_gross_er # $350
    demo_fee_delta = demo_fee_after - demo_fee_now  # +$150

    demo_q = [0.25, 0.25, 0.25, 0.85]  # sum = $1.60
    demo_12m_sum = sum(demo_q)
    demo_12m_yield = demo_12m_sum / demo_nav       # 1.60 / 60 = 2.6667%
    demo_latest_ann = (demo_q[-1] * 4) / demo_nav  # 3.40 / 60 = 5.6667%
    demo_recurring_yield = (0.25 * 4) / demo_nav   # 1.00 / 60 = 1.6667%

    print(f"DEMO NAV: ${demo_nav:.2f}, Close: ${demo_close:.2f}, Premium: +{demo_prem_disc * 100:.2f}%")
    print(f"DEMO Net ER: {demo_net_er * 100:.2f}% (${demo_fee_now:.0f}/yr) -> Gross ER: {demo_gross_er * 100:.2f}% (${demo_fee_after:.0f}/yr), +${demo_fee_delta:.0f}/yr")
    print(f"DEMO 12m Sum: ${demo_12m_sum:.2f} -> 12m Trailing Yield: {demo_12m_yield * 100:.2f}%")
    print(f"DEMO Latest Q4 Annualized: ${demo_q[-1]*4:.2f} -> Distribution Yield: {demo_latest_ann * 100:.2f}%")
    print(f"DEMO Recurring Dividend Only: $1.00 -> {demo_recurring_yield * 100:.2f}%")

    assert demo_nav == 60.00
    assert abs(demo_prem_disc - 0.004) < 1e-12
    assert abs(demo_net_er - 0.0020) < 1e-12
    assert abs(demo_fee_delta - 150.0) < 1e-9
    assert round(demo_12m_yield * 100, 2) == 2.67
    assert round(demo_latest_ann * 100, 2) == 5.67
    assert round(demo_recurring_yield * 100, 2) == 1.67

    print("\n=== 6. Self-Test Exercise 4 (MIDQ ETF Cross-Check) ===")
    midq_assets = 2_480_000_000.0  # $24.80 亿美元
    midq_shares = 40_000_000.0     # 4,000 万份
    midq_nav = midq_assets / midq_shares  # $62.00
    midq_close = 61.92
    midq_disc = (midq_close - midq_nav) / midq_nav  # -0.1290%
    print(f"MIDQ NAV: ${midq_nav:.2f}, Close: ${midq_close:.2f}, Discount: {midq_disc * 100:.2f}%")
    assert midq_nav == 62.00
    assert round(midq_disc * 100, 2) == -0.13

    print("\nALL ASSERTIONS PASSED SUCCESSFULLY!")


if __name__ == "__main__":
    main()
