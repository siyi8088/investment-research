import os
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

# Light institutional theme aligned with Part 1 and us_treasury_guide
plt.rcParams["font.sans-serif"] = ["PingFang SC", "Arial Unicode MS", "Heiti TC", "STHeiti"]
plt.rcParams["axes.unicode_minus"] = False

BG = "#FFFFFF"
GRID = "#E2E8F0"
TEXT = "#0F172A"
MUTED = "#475569"

C_DEF = "#5B7A99"   # Low-vol defense (5Y)
C_BAL = "#1B365D"   # Balanced ballast (5-10Y)
C_UL  = "#B91C1C"   # Ultra-long macro tool (30Y)

out_dir = "/Users/siyi/Documents/code/investment-research/articles/china_treasury_guide/assets"
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "02_cgb_etf_landscape_2026.png")

# Order top-to-bottom: 5Y -> 5-10Y -> 7-10Y -> 10Y -> 30Y -> 30Y
items = [
    ("511010 国泰5年国债ETF (5Y)", 101.53, "约 101.5 亿元｜1 手约 1.42 万元", C_DEF),
    ("511020 平安5-10年国债ETF (5-10Y)", 68.6, "约 68.6 亿元｜1 手约 1.19 万元", C_BAL),
    ("511520 富国政金债ETF (7-10Y政金)", 475.0, "约 470–480 亿元｜1 手约 1.19 万元", C_BAL),
    ("511260 国泰10年国债ETF (10Y)", 246.01, "约 246.0 亿元｜1 手约 1.36 万元", C_BAL),
    ("511130 博时30年国债ETF (30Y)", 295.0, "约 280–314 亿元｜1 手约 1.12 万元", C_UL),
    ("511090 鹏扬30年国债ETF (30Y含特国)", 447.0, "约 444–450 亿元｜1 手约 1.22 万元", C_UL),
]

# Reverse so the shortest duration sits at the top in barh
items_rev = list(reversed(items))
labels = [x[0] for x in items_rev]
values = [x[1] for x in items_rev]
notes = [x[2] for x in items_rev]
colors = [x[3] for x in items_rev]

fig, ax = plt.subplots(figsize=(11.5, 6.2), dpi=300)
fig.patch.set_facecolor(BG)
ax.set_facecolor(BG)

y = range(len(labels))
bars = ax.barh(y, values, height=0.56, color=colors, zorder=3)

ax.grid(axis="x", color=GRID, linestyle="--", linewidth=0.9, zorder=0)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color("#94A3B8")
ax.spines["bottom"].set_color("#94A3B8")

for bar, note, c in zip(bars, notes, colors):
    w = bar.get_width()
    ax.text(
        w + 8.0,
        bar.get_y() + bar.get_height() / 2,
        note,
        va="center",
        ha="left",
        fontsize=9.8,
        fontweight="bold",
        color=c,
    )

ax.set_yticks(list(y))
ax.set_yticklabels(labels, fontsize=10.3, color=TEXT)
ax.set_xlim(0, 720)
ax.set_xlabel("资产规模（亿元人民币）", fontsize=10.8, color=TEXT, labelpad=8)
ax.tick_params(axis="x", labelsize=9.8, colors=MUTED)

legend_handles = [
    Patch(facecolor=C_DEF, label="低波防守（5 年期）"),
    Patch(facecolor=C_BAL, label="平衡压舱（5–10 年期）"),
    Patch(facecolor=C_UL, label="超长弹性（30 年期）"),
]
ax.legend(
    handles=legend_handles,
    loc="upper right",
    frameon=True,
    facecolor="#F8FAFC",
    edgecolor="#CBD5E1",
    fontsize=9.5,
)

# Info callout in bottom-right clear area (around y=0..1, x=430..700 -> wait: bottom bar y=0 is 511090 (447), y=1 is 511130 (295)!
# Actually the clearest open space is around y=4 (511020, w=68.6) or y=5 (511010, w=101.53)! Let's place info box at top-right below legend, or check after plotting!
ax.text(
    450,
    4.02,
    "共同特征：\n• 综合运作费率 0.20%/年\n• 免印花税｜支持 T+0 回转\n• 1 手（100 份）均超 1.1 万元",
    fontsize=9.3,
    color=TEXT,
    linespacing=1.45,
    va="center",
    ha="left",
    bbox=dict(boxstyle="round,pad=0.55", facecolor="#F8FAFC", edgecolor="#94A3B8", linewidth=1.0),
    zorder=5,
)

ax.set_title(
    "2026 年底主流场内国债与政金债 ETF：久期阶梯、规模与 1 手门槛",
    fontsize=13.3,
    fontweight="bold",
    color=TEXT,
    pad=14,
    loc="left",
)

fig.text(
    0.055,
    0.018,
    "数据口径：2026 年三季报及 11–12 月公开行情参考；511520 为政金债 ETF（准利率债），各品种净值与规模随交易日实时变动。",
    fontsize=8.8,
    color=MUTED,
)

plt.tight_layout(rect=[0, 0.045, 1, 1])
plt.savefig(out_path, dpi=300, facecolor=BG)
print(f"Saved chart to {out_path}")
