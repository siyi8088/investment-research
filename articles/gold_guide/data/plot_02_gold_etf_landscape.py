import os
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

# Light institutional theme aligned with china_treasury_guide and Gold Part 1
plt.rcParams["font.sans-serif"] = ["PingFang SC", "Arial Unicode MS", "Heiti TC", "STHeiti"]
plt.rcParams["axes.unicode_minus"] = False

BG = "#FFFFFF"
GRID = "#E2E8F0"
TEXT = "#0F172A"
MUTED = "#475569"

C_TRAD = "#1B365D"   # Deep Navy: 0.60%/yr liquidity leaders
C_LOW  = "#D97757"   # Warm Terracotta: 0.20%/yr low-fee long-hold tier

out_dir = "/Users/siyi/Documents/code/investment-research/articles/gold_guide/assets"
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "02_gold_etf_fee_and_scale_2026.png")

items = [
    ("518880 华安黄金ETF", 845.0, "约 840–850 亿元｜费率 0.60%/年（1 手约 760 元）", C_TRAD),
    ("159937 博时黄金ETF", 388.0, "约 360–417 亿元｜费率 0.60%/年（1 手约 760 元）", C_TRAD),
    ("159934 易方达黄金ETF", 335.0, "约 310–360 亿元｜费率 0.60%/年（1 手约 790 元）", C_TRAD),
    ("518850 华夏黄金ETF", 160.0, "约 150–170 亿元｜低费率 0.20%/年（1 手约 760 元）", C_LOW),
    ("518660 工银黄金ETF", 80.0,  "约 80 亿元｜低费率 0.20%/年（1 手约 760 元）", C_LOW),
]

items_rev = list(reversed(items))
labels = [x[0] for x in items_rev]
values = [x[1] for x in items_rev]
notes = [x[2] for x in items_rev]
colors = [x[3] for x in items_rev]

fig, ax = plt.subplots(figsize=(11.8, 6.0), dpi=300)
fig.patch.set_facecolor(BG)
ax.set_facecolor(BG)

y = list(range(len(labels)))
bars = ax.barh(y, values, height=0.55, color=colors, zorder=3)

ax.grid(axis="x", color=GRID, linestyle="--", linewidth=0.9, zorder=0)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color("#94A3B8")
ax.spines["bottom"].set_color("#94A3B8")

for bar, note, c in zip(bars, notes, colors):
    w = bar.get_width()
    ax.text(
        w + 15.0,
        bar.get_y() + bar.get_height() / 2,
        note,
        va="center",
        ha="left",
        fontsize=9.5,
        fontweight="bold",
        color=c,
        bbox=dict(facecolor=BG, edgecolor="none", pad=1.2),
        zorder=4,
    )

legend_handles = [
    Patch(facecolor=C_TRAD, label="高流动性龙头档（综合费率 0.60%/年：0.50% 管理 + 0.10% 托管）"),
    Patch(facecolor=C_LOW,  label="低费率长持档（综合费率 0.20%/年：0.15% 管理 + 0.05% 托管）"),
]
ax.legend(
    handles=legend_handles,
    loc="center right",
    bbox_to_anchor=(0.985, 0.56),
    frameon=True,
    facecolor="#F8FAFC",
    edgecolor="#CBD5E1",
    fontsize=9.1,
)

ax.text(
    755,
    0.72,
    "选品权衡：\n• 波段与大资金进出 → 优先看盘口深度（518880 等）\n• 长期底仓配置 → 0.20%/年每年省 0.40% 持有磨损\n• 共同机制：跟踪 Au99.99｜支持 T+0｜免印花税",
    fontsize=9.1,
    color=TEXT,
    linespacing=1.50,
    va="center",
    ha="left",
    bbox=dict(boxstyle="round,pad=0.55", facecolor="#FFF7ED", edgecolor="#D97757", linewidth=1.0),
    zorder=5,
)

ax.set_yticks(y)
ax.set_yticklabels(labels, fontsize=10.2, color=TEXT)
ax.set_xlim(0, 1460)
ax.set_xlabel("资产规模（亿元人民币）", fontsize=10.8, color=TEXT, labelpad=8)
ax.tick_params(axis="x", labelsize=9.8, colors=MUTED)

ax.set_title(
    "2026 年底国内主流场内黄金 ETF：资产规模与“3 倍费率差”两级梯队",
    fontsize=13.2,
    fontweight="bold",
    color=TEXT,
    pad=15,
    loc="left",
)

fig.text(
    0.045,
    0.018,
    "数据口径：截至 2026 年 12 月中下旬公开基金规模与行情参考；1 份约对应 0.01 克黄金，1 手（100 份）门槛约 750–790 元。",
    fontsize=8.7,
    color=MUTED,
)

plt.tight_layout(rect=[0, 0.045, 1, 1])
plt.savefig(out_path, dpi=300, facecolor=BG)
print(f"Saved chart to {out_path}")
