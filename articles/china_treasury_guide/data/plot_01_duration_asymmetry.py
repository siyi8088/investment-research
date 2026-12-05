import os
import numpy as np
import matplotlib.pyplot as plt

# Light institutional theme aligned with us_treasury_guide
plt.rcParams["font.sans-serif"] = ["PingFang SC", "Arial Unicode MS", "Heiti TC", "STHeiti"]
plt.rcParams["axes.unicode_minus"] = False

BG = "#FFFFFF"
GRID = "#E2E8F0"
ZERO_LINE = "#334155"
TEXT = "#0F172A"
MUTED = "#475569"

C_COUPON = "#1B365D"   # Deep Navy
C_P50 = "#D97757"      # Warm Terracotta
C_P100 = "#B91C1C"     # Brick Red

out_dir = "/Users/siyi/Documents/code/investment-research/articles/china_treasury_guide/assets"
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "01_cgb_coupon_vs_duration_drawdown.png")

labels = [
    "1 年期\n(久期 0.99年)",
    "3 年期\n(久期 2.93年)",
    "5 年期\n(久期 4.80年)",
    "10 年期\n(久期 9.22年)",
    "30 年期\n(久期 22.36年)",
]

coupon = np.array([1.18, 1.22, 1.35, 1.58, 2.04])
shock_50 = np.array([-0.49, -1.45, -2.37, -4.49, -10.45])
shock_100 = np.array([-0.98, -2.87, -4.67, -8.76, -19.59])

x = np.arange(len(labels))
width = 0.25

fig, ax = plt.subplots(figsize=(11.5, 6.4), dpi=300)
fig.patch.set_facecolor(BG)
ax.set_facecolor(BG)

ax.grid(axis="y", color=GRID, linestyle="--", linewidth=0.9, zorder=0)
ax.axhline(0, color=ZERO_LINE, linewidth=1.3, zorder=2)

bars1 = ax.bar(x - width, coupon, width, label="1 年票息收入（参考年化收益率）", color=C_COUPON, zorder=3)
bars2 = ax.bar(x, shock_50, width, label="利率反弹 +50bp 净价变动", color=C_P50, zorder=3)
bars3 = ax.bar(x + width, shock_100, width, label="利率反弹 +100bp 净价变动", color=C_P100, zorder=3)

# Value annotations
for bar in bars1:
    h = bar.get_height()
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        h + 0.35,
        f"+{h:.2f}%",
        ha="center",
        va="bottom",
        fontsize=9.2,
        fontweight="bold",
        color=C_COUPON,
    )

for bar in bars2:
    h = bar.get_height()
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        h - 0.38,
        f"{h:.2f}%",
        ha="center",
        va="top",
        fontsize=9.2,
        fontweight="bold",
        color=C_P50,
    )

for bar in bars3:
    h = bar.get_height()
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        h - 0.38,
        f"{h:.2f}%",
        ha="center",
        va="top",
        fontsize=9.2,
        fontweight="bold",
        color=C_P100,
    )

# Callout box pointing to left edge of 30Y -10.45% bar in clean open space
ax.annotate(
    "低利率下的不对称风险：\n30年期年票息仅 2.04%，\n利率反弹 50bp 即回撤 -10.45%\n（需约 5.1 年票息才能填平）",
    xy=(3.875, -8.2),
    xytext=(2.22, -13.8),
    fontsize=10.2,
    color="#7F1D1D",
    linespacing=1.45,
    ha="left",
    va="center",
    bbox=dict(boxstyle="round,pad=0.6", facecolor="#FEF2F2", edgecolor="#DC2626", linewidth=1.1),
    arrowprops=dict(arrowstyle="->", color="#DC2626", lw=1.4, connectionstyle="arc3,rad=0.15"),
    zorder=5,
)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color("#94A3B8")
ax.spines["bottom"].set_color("#94A3B8")

ax.set_xticks(x)
ax.set_xticklabels(labels, fontsize=10.5, color=TEXT)
ax.tick_params(axis="x", pad=8)
ax.set_ylim(-23.0, 5.2)
ax.set_ylabel("收益率 / 净价变动幅度（%）", fontsize=11, color=TEXT, labelpad=8)
ax.yaxis.set_major_formatter(lambda v, _: f"{v:+.0f}%" if v != 0 else "0%")
ax.tick_params(axis="y", labelsize=10, colors=MUTED)

ax.legend(
    loc="lower left",
    bbox_to_anchor=(0.015, 0.04),
    frameon=True,
    facecolor="#F8FAFC",
    edgecolor="#CBD5E1",
    fontsize=9.8,
)

ax.set_title(
    "2026 年底低利率水位下：不同期限中国国债“年票息” vs “利率反弹净价回撤”",
    fontsize=13.5,
    fontweight="bold",
    color=TEXT,
    pad=16,
    loc="left",
)

fig.text(
    0.075,
    0.018,
    "数据口径：2026 年 12 月上旬中债收益率曲线参考水位，平价模拟债券精确现值重定价（1–5 年按年付息，10–30 年半年付息）。",
    fontsize=9.0,
    color=MUTED,
)

plt.tight_layout(rect=[0, 0.045, 1, 1])
plt.savefig(out_path, dpi=300, facecolor=BG)
print(f"Saved chart to {out_path}")
