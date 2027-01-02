"""Episode 01 numerical verification script: fictional 5-stock ETF basket, stress scenarios,
Markowitz diversification floor, and self-test exercises.
"""
import math

# 1. Fictional 5-Stock ETF Basket ("美股五强 ETF" - hypothetical)
stocks = [
    ("公司 A（云计算与软件）", 200.00, 5000),
    ("公司 B（半导体制造）",   100.00, 10000),
    ("公司 C（医疗器械）",      50.00, 20000),
    ("公司 D（消费零售）",     250.00, 4000),
    ("公司 E（工业与能源）",   125.00, 8000),
]

shares_outstanding = 50_000
init_values = [p * q for _, p, q in stocks]
total_init_nav_assets = sum(init_values)
init_nav = total_init_nav_assets / shares_outstanding

print("=== Initial Fictional ETF Basket ===")
for (name, p, q), val in zip(stocks, init_values):
    w = val / total_init_nav_assets
    per_etf_share = q / shares_outstanding
    per_etf_val = val / shares_outstanding
    print(f"{name}: P=${p:.2f}, Q={q:,}, Val=${val:,.2f}, W={w:.1%}, PerETF={per_etf_share:.2f} sh (${per_etf_val:.2f})")
print(f"Total Assets: ${total_init_nav_assets:,.2f} | Shares: {shares_outstanding:,} | NAV: ${init_nav:.2f}\n")

# 2. Three Stress Scenarios
scenarios = {
    "情景 A：单股踩雷分化": [0.25, -0.60, 0.10, 0.15, -0.05],
    "情景 B：全市场系统性熊市": [-0.32, -0.40, -0.22, -0.28, -0.38],
    "情景 C：单股翻倍黑马": [1.20, 0.05, -0.05, 0.10, 0.00],
}

print("=== Three Scenarios ===")
for label, rets in scenarios.items():
    end_vals = [v * (1 + r) for v, r in zip(init_values, rets)]
    end_total = sum(end_vals)
    end_nav = end_total / shares_outstanding
    etf_ret = end_nav / init_nav - 1.0
    print(f"{label}:")
    for (name, p, _), r, ev in zip(stocks, rets, end_vals):
        print(f"  {name}: end_P=${p*(1+r):.2f} ({r:+.1%}), end_Val=${ev:,.2f}, end_W={ev/end_total:.2%}")
    print(f"  Total=${end_total:,.2f} | End NAV=${end_nav:.2f} | ETF Return={etf_ret:+.2%}\n")

# 3. Advanced: Equal-Weighted Portfolio Volatility Floor
sigma = 0.30  # 30% annualized stock volatility
var = sigma ** 2
print("=== Diversification Volatility Floor (sigma=30%) ===")
for rho in [0.30, 0.80]:
    cov = rho * var
    print(f"Pairwise correlation rho = {rho:.2f} (Cov = {cov:.4f}):")
    for n in [1, 2, 5, 10, 20, 50, 500, None]:
        if n is None:
            p_var = cov
            n_str = "∞"
        else:
            p_var = var / n + (1 - 1 / n) * cov
            n_str = str(n)
        print(f"  N={n_str:>3}: var={p_var:.6f}, vol={math.sqrt(p_var):.2%}")
    print()

# 4. Self-test Exercise 1 verification
# Hypothetical 4-stock ETF: 4 stocks each $500,000 (total $2,000,000), 40,000 ETF shares -> NAV = $50.00
# After 1 year: Stock 1 (-50%), Stock 2 (+20%), Stock 3 (+10%), Stock 4 (-4%), liabilities $4,000 (0.20% expense)
ex1_init = [500_000] * 4
ex1_rets = [-0.50, 0.20, 0.10, -0.04]
ex1_end_gross = sum(v * (1 + r) for v, r in zip(ex1_init, ex1_rets))
ex1_liab = 4_000
ex1_end_net = ex1_end_gross - ex1_liab
ex1_shares = 40_000
ex1_nav_gross = ex1_end_gross / ex1_shares
ex1_nav_net = ex1_end_net / ex1_shares
ex1_ret_gross = ex1_nav_gross / 50.0 - 1
ex1_ret_net = ex1_nav_net / 50.0 - 1
print("=== Self-Test Ex 1 ===")
print(f"Gross Assets=${ex1_end_gross:,.2f} -> Gross NAV=${ex1_nav_gross:.2f} ({ex1_ret_gross:+.2%})")
print(f"Net Assets=${ex1_end_net:,.2f} -> Net NAV=${ex1_nav_net:.2f} ({ex1_ret_net:+.2%})")

# 5. Self-test Exercise 3 verification
# Equal-weight N=10 stocks, sigma=40%, rho=0.25 vs rho=0.75
s3 = 0.40
v3 = s3 ** 2
for rho in [0.25, 0.75]:
    cov3 = rho * v3
    vol_10 = math.sqrt(v3 / 10 + 0.9 * cov3)
    vol_inf = math.sqrt(cov3)
    print(f"Ex3 rho={rho}: N=10 vol={vol_10:.2%}, N=inf vol={vol_inf:.2%}")
