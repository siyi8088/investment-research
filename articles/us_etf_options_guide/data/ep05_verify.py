#!/usr/bin/env python3
"""
Episode 05 Verification Script:
Verify all numerical calculations in 05_ETF的收益从哪里来.md
1. Ex-dividend NAV drop & holding period total return example (TRDEMO)
2. Price Return vs Total Return 10-year divergence example (Fund A vs Fund B)
3. Drawdown asymmetry table & volatility drag (+50% / -50%)
4. S&P 500 historical closing peak-to-trough drawdowns (2007-2009, 2020, 2022)
5. Self-test Exercise 2 (DIVX total return & reinvestment)
6. Self-test Exercise 3 (Drawdown & volatility drag)
7. Self-test Exercise 4 (UTLX Stage-1 Capstone premium/discount check)
"""

from decimal import Decimal, ROUND_HALF_UP


def r2(val: Decimal) -> Decimal:
    return val.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def main() -> None:
    print("=== 1. Ex-Dividend & Total Return Example (TRDEMO) ===")
    shares0 = Decimal("100")
    nav0 = Decimal("100.00")
    cost0 = shares0 * nav0  # $10,000.00

    nav_pre_ex = Decimal("104.00")
    div_ps = Decimal("2.00")
    nav_ex = nav_pre_ex - div_ps  # $102.00
    wealth_ex = shares0 * nav_ex + shares0 * div_ps  # $10,400.00
    assert nav_ex == Decimal("102.00")
    assert wealth_ex == Decimal("10400.00")

    nav_end = Decimal("106.00")
    price_ret = (nav_end - nav0) / nav0  # 6.00%
    simple_tr = (nav_end - nav0 + div_ps) / nav0  # 8.00%
    simple_end_val = shares0 * nav_end + shares0 * div_ps  # $10,800.00

    # Reinvestment on ex-date at $102.00
    new_shares = (shares0 * div_ps) / nav_ex
    total_shares_reinv = shares0 + new_shares
    reinv_end_val = total_shares_reinv * nav_end
    reinv_tr = (reinv_end_val - cost0) / cost0

    print(f"Price Return: {price_ret * 100:.2f}%")
    print(f"Simple Total Return (no reinvest): {simple_tr * 100:.2f}% (End value: ${simple_end_val:.2f})")
    print(f"New shares bought @ $102: {new_shares:.4f} -> Total shares: {total_shares_reinv:.4f}")
    print(f"Reinvested End Value: ${reinv_end_val:.2f}, Total Return: {reinv_tr * 100:.4f}% (~{r2(reinv_tr * 100)}%)")

    assert price_ret == Decimal("0.06")
    assert simple_tr == Decimal("0.08")
    assert simple_end_val == Decimal("10800.00")
    assert r2(reinv_end_val) == Decimal("10807.84")
    assert r2(reinv_tr * 100) == Decimal("8.08")

    print("\n=== 2. 10-Year Price Chart vs Total Return Illusion ===")
    # Both earn 8.00% total return per year for 10 years, starting at $100
    # Fund A: 4.00% price growth + 4.00% dividend yield (reinvested)
    # Fund B: 7.50% price growth + 0.50% dividend yield (reinvested)
    p0 = Decimal("100")
    tr_10y = p0 * (Decimal("1.08") ** 10)
    fund_a_pr_10y = p0 * (Decimal("1.04") ** 10)
    fund_b_pr_10y = p0 * (Decimal("1.075") ** 10)

    tr_10y_pct = (tr_10y / p0 - 1) * 100
    a_pr_pct = (fund_a_pr_10y / p0 - 1) * 100
    b_pr_pct = (fund_b_pr_10y / p0 - 1) * 100
    pr_gap_pp = b_pr_pct - a_pr_pct

    print(f"10Y Total Return (both): ${r2(tr_10y)} (+{r2(tr_10y_pct)}%)")
    print(f"Fund A Price Only (4%/yr): ${r2(fund_a_pr_10y)} (+{r2(a_pr_pct)}%)")
    print(f"Fund B Price Only (7.5%/yr): ${r2(fund_b_pr_10y)} (+{r2(b_pr_pct)}%)")
    print(f"Price chart illusion gap: {r2(pr_gap_pp)} percentage points")

    assert r2(tr_10y) == Decimal("215.89")
    assert r2(tr_10y_pct) == Decimal("115.89")
    assert r2(fund_a_pr_10y) == Decimal("148.02")
    assert r2(a_pr_pct) == Decimal("48.02")
    assert r2(fund_b_pr_10y) == Decimal("206.10")
    assert r2(b_pr_pct) == Decimal("106.10")
    assert r2(pr_gap_pp) == Decimal("58.08")

    print("\n=== 3. Drawdown Asymmetry & Volatility Drag ===")
    for dd in [Decimal("0.10"), Decimal("0.20"), Decimal("0.30"), Decimal("0.50"), Decimal("0.60")]:
        req = dd / (1 - dd) * 100
        print(f"Drawdown -{dd*100:.0f}% -> Required Gain to Break Even: +{r2(req)}%")

    assert r2(Decimal("0.10") / Decimal("0.90") * 100) == Decimal("11.11")
    assert r2(Decimal("0.20") / Decimal("0.80") * 100) == Decimal("25.00")
    assert r2(Decimal("0.30") / Decimal("0.70") * 100) == Decimal("42.86")
    assert r2(Decimal("0.50") / Decimal("0.50") * 100) == Decimal("100.00")
    assert r2(Decimal("0.60") / Decimal("0.40") * 100) == Decimal("150.00")

    # Volatility drag: +50% then -50%
    v_drag = Decimal("100") * Decimal("1.50") * Decimal("0.50")
    assert v_drag == Decimal("75.00")
    print(f"Volatility drag (+50% then -50%): $100 -> $150 -> ${v_drag:.2f} (-25.00%)")

    print("\n=== 4. S&P 500 Historical Closing Peak-to-Trough Drawdowns ===")
    sp_bears = [
        ("2007-2009 GFC", Decimal("1565.15"), Decimal("676.53")),
        ("2020 COVID-19", Decimal("3386.15"), Decimal("2237.40")),
        ("2022 Rate-Hike", Decimal("4796.56"), Decimal("3577.03")),
    ]
    expected_dds = [Decimal("56.78"), Decimal("33.92"), Decimal("25.43")]
    for (name, peak, trough), exp_dd in zip(sp_bears, expected_dds):
        dd_pct = (peak - trough) / peak * 100
        req_gain = (peak - trough) / trough * 100
        print(f"{name}: {peak} -> {trough} | Drawdown: -{r2(dd_pct)}% | Gain needed from trough: +{r2(req_gain)}%")
        assert r2(dd_pct) == exp_dd

    print("\n=== 5. Self-Test Exercise 2 (DIVX) ===")
    d_shares0 = Decimal("200")
    d_nav0 = Decimal("50.00")
    d_cost0 = d_shares0 * d_nav0  # $10,000.00
    d_nav_pre_ex = Decimal("52.00")
    d_div = Decimal("1.00")
    d_nav_ex = d_nav_pre_ex - d_div  # $51.00
    d_nav_end = Decimal("56.10")

    d_pr = (d_nav_end - d_nav0) / d_nav0 * 100  # 12.20%
    d_simple_tr = (d_nav_end - d_nav0 + d_div) / d_nav0 * 100  # 14.20%
    d_simple_val = d_shares0 * d_nav_end + d_shares0 * d_div  # $11,420.00

    d_cash_div = d_shares0 * d_div  # $200.00
    d_new_shares = d_cash_div / d_nav_ex  # 200 / 51 = 3.9215686...
    d_tot_shares = d_shares0 + d_new_shares
    d_reinv_val = d_tot_shares * d_nav_end  # 203.9215686... * 56.10 = 11440.00 exact!
    # Wait: 56.10 / 51.00 = 1.10 exact! So 200 * 1.10 = 220 -> 11220 + 220 = 11440.00 exact!
    d_reinv_tr = (d_reinv_val - d_cost0) / d_cost0 * 100  # 14.40% exact!

    print(f"DIVX Price Return: +{r2(d_pr)}%")
    print(f"DIVX Simple TR: +{r2(d_simple_tr)}% (End value: ${r2(d_simple_val)})")
    print(f"DIVX New shares: {d_new_shares:.4f}, Total shares: {d_tot_shares:.4f}")
    print(f"DIVX Reinvested End Value: ${r2(d_reinv_val)}, Reinvested TR: +{r2(d_reinv_tr)}%")

    assert d_pr == Decimal("12.20")
    assert d_simple_tr == Decimal("14.20")
    assert d_simple_val == Decimal("11420.00")
    assert r2(d_reinv_val) == Decimal("11440.00")
    assert r2(d_reinv_tr) == Decimal("14.40")

    print("\n=== 6. Self-Test Exercise 3 (Drawdown & Volatility Drag) ===")
    ex3_dd = (Decimal("200") - Decimal("120")) / Decimal("200") * 100  # 40.00%
    ex3_req = (Decimal("200") - Decimal("120")) / Decimal("120") * 100  # 66.67%
    ex3_vol_val = Decimal("100") * Decimal("1.40") * Decimal("0.60")  # 84.00 -> -16.00%
    print(f"Ex3 Drawdown: -{r2(ex3_dd)}%, Required Gain: +{r2(ex3_req)}%")
    print(f"Ex3 Vol Drag (+40% then -40%): $100 -> $140 -> ${r2(ex3_vol_val)} (-16.00%)")
    assert ex3_dd == Decimal("40")
    assert r2(ex3_req) == Decimal("66.67")
    assert ex3_vol_val == Decimal("84.00")

    print("\n=== 7. Self-Test Exercise 4 (UTLX Stage-1 Capstone) ===")
    utlx_assets = Decimal("1800000000")  # $18.00 亿美元
    utlx_shares = Decimal("45000000")    # 4,500 万份
    utlx_nav = utlx_assets / utlx_shares  # $40.00
    utlx_close = Decimal("40.08")
    utlx_prem = (utlx_close - utlx_nav) / utlx_nav * 100  # +0.20%
    utlx_dd_req = Decimal("0.28") / Decimal("0.72") * 100  # 38.89%
    print(f"UTLX NAV: ${utlx_nav:.2f}, Close: ${utlx_close:.2f}, Premium: +{r2(utlx_prem)}%, 28% DD req gain: +{r2(utlx_dd_req)}%")
    assert utlx_nav == Decimal("40.00")
    assert utlx_prem == Decimal("0.20")
    assert r2(utlx_dd_req) == Decimal("38.89")

    print("\nALL ASSERTIONS PASSED SUCCESSFULLY!")


if __name__ == "__main__":
    main()
