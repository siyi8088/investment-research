import os
import matplotlib.pyplot as plt

# Light institutional theme aligned with china_treasury_guide and us_treasury_guide
plt.rcParams["font.sans-serif"] = ["PingFang SC", "Arial Unicode MS", "Heiti TC", "STHeiti"]
plt.rcParams["axes.unicode_minus"] = False

BG = "#FFFFFF"
GRID = "#E2E8F0"
TEXT = "#0F172A"
MUTED = "#475569"

C_JEWEL   = "#B91C1C"  # Brick red: retail jewelry with tax + brand + craft premium
C_BAR     = "#D97757"  # Warm terracotta: retail investment bar
C_SGE     = "#1B365D"  # Deep navy: SGE Au99.99 benchmark
C_INTL    = "#5B7A99"  # Slate blue: London spot converted to CNY
C_RECYCLE = "#64748B"  # Cool gray: buyback floor

out_dir = "/Users/siyi/Documents/code/investment-research/articles/gold_guide/assets"
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "01_china_gold_price_ladder_2026.png")

items = [
    ("品牌足金首饰挂牌价\n（周大福 / 老凤祥等）", 1106.5, "1,100–1,113 元/克（含税制+品牌+工费）", C_JEWEL),
    ("投资金条参考价\n（银行 / 终端标准金条）", 808.0, "约 808 元/克（较现货 +16 元）", C_BAR),
    ("上金所 Au99.99 现货\n（国内市场定价锚）", 792.0, "约 792 元/克（基准原料金）", C_SGE),
    ("国际现货金折算价\n（3,655 美元 × 6.706）", 788.0, "约 788 元/克（溢价约 +4 元）", C_INTL),
    ("实体旧金回收参考价\n（个人变现底价）", 778.5, "777–780 元/克（折价约 13 元）", C_RECYCLE),
]

items_rev = list(reversed(items))
labels = [x[0] for x in items_rev]
values = [x[1] for x in items_rev]
notes = [x[2] for x in items_rev]
colors = [x[3] for x in items_rev]

fig, ax = plt.subplots(figsize=(11.8, 6.2), dpi=300)
fig.patch.set_facecolor(BG)
ax.set_facecolor(BG)

y = list(range(len(labels)))
bars = ax.barh(y, values, height=0.56, color=colors, zorder=3)

ax.grid(axis="x", color=GRID, linestyle="--", linewidth=0.9, zorder=0)
ax.axvline(792.0, color="#1B365D", linestyle=":", linewidth=1.1, alpha=0.65, zorder=2)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color("#94A3B8")
ax.spines["bottom"].set_color("#94A3B8")

for bar, note, c in zip(bars, notes, colors):
    w = bar.get_width()
    ax.text(
        w + 18.0,
        bar.get_y() + bar.get_height() / 2,
        note,
        va="center",
        ha="left",
        fontsize=9.4,
        fontweight="bold",
        color=c,
        bbox=dict(facecolor=BG, edgecolor="none", pad=1.2),
        zorder=4,
    )

# Clean callout box in open right space, arrow routing outside bar labels
ax.annotate(
    "把品牌首饰当投资的真实损耗：\n一买一卖即刻折损约 320–336 元/克\n（折合本金直接缩水约 29%–30%）；\n2025 年 11 月税改后，非投资金饰\n与原料金的价差进一步拉大。",
    xy=(1106.5, 3.70),
    xytext=(1245, 1.50),
    fontsize=9.2,
    color="#7F1D1D",
    linespacing=1.45,
    ha="left",
    va="center",
    bbox=dict(boxstyle="round,pad=0.6", facecolor="#FEF2F2", edgecolor="#DC2626", linewidth=1.1),
    arrowprops=dict(arrowstyle="->", color="#DC2626", lw=1.35, connectionstyle="arc3,rad=0.14"),
    zorder=5,
)

ax.set_yticks(y)
ax.set_yticklabels(labels, fontsize=10.0, color=TEXT)
ax.set_xlim(0, 1780)
ax.set_xlabel("人民币价格（元/克）", fontsize=10.8, color=TEXT, labelpad=8)
ax.tick_params(axis="x", labelsize=9.8, colors=MUTED)

ax.set_title(
    "2026 年 12 月下旬中国黄金全链条价格阶梯：从原料到零售的隐性磨损",
    fontsize=13.2,
    fontweight="bold",
    color=TEXT,
    pad=15,
    loc="left",
)

fig.text(
    0.045,
    0.018,
    "数据口径：2026 年 12 月中下旬上金所 Au99.99、伦敦现货金与人民币汇率中间价（6.7060）及国内主流珠宝品牌终端挂牌参考区间。",
    fontsize=8.7,
    color=MUTED,
)

plt.tight_layout(rect=[0, 0.045, 1, 1])
plt.savefig(out_path, dpi=300, facecolor=BG)
print(f"Saved chart to {out_path}")
