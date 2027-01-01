"""第 02 讲《指数编制方程：加权机制、GICS 分类与限权算法》：手机端单图大字号制图与全项算式验算脚本"""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams['font.sans-serif'] = ['STHeiti', 'PingFang HK', 'Arial Unicode MS', 'sans-serif']
plt.rcParams['axes.unicode_minus'] = False

OUT_DIR = '/Users/siyi/Documents/code/investment-research/articles/us_etf_options_guide/assets'
os.makedirs(OUT_DIR, exist_ok=True)


def cap_legacy(raw_weights: dict[str, float]) -> dict[str, float]:
    """2024 年 9 月前旧规：
    1) 单股 >24% 封顶 23%，多出权重按比例分给其余未封顶成分股；
    2) 权重 >4.8% 的大权重组若合计 >50%，将其中排位最小者削减至 4.5%，
       释放出的超额权重按比例全部分流给权重 <4.5% 的中小成分股（'Rest'）。
    """
    w = raw_weights.copy()
    # 第一步：单股 24% -> 23% 封顶
    while True:
        over = [k for k, v in w.items() if k != 'Rest' and v > 24.0]
        if not over:
            break
        excess = 0.0
        for k in over:
            excess += w[k] - 23.0
            w[k] = 23.0
        receivers = [k for k in w if k not in over]
        tot = sum(w[k] for k in receivers)
        for k in receivers:
            w[k] += excess * (w[k] / tot)

    # 第二步：>4.8% 集合合计 >50% 时，砍排位最小巨头至 4.5%，释放权重全流向 <4.5% 中小股
    while True:
        large = [k for k, v in w.items() if k != 'Rest' and v > 4.8]
        if sum(w[k] for k in large) <= 50.0 or not large:
            break
        smallest = min(large, key=lambda k: w[k])
        excess = w[smallest] - 4.5
        w[smallest] = 4.5
        w['Rest'] += excess
    return {k: round(v, 2) for k, v in w.items()}


def cap_new_sep2024(raw_weights: dict[str, float]) -> dict[str, float]:
    """2024 年 9 月 23 日起新规：>4.8% 集合（共 K 家）合计超 50% 时，
    全组按内部占比等比缩容至 45%（单股下限 4.5%），释放权重全流向中小成分股。
    """
    w = raw_weights.copy()
    large = [k for k, v in w.items() if k != 'Rest' and v > 4.8]
    large_sum = sum(w[k] for k in large)
    if large_sum > 50.0:
        for k in large:
            w[k] = max(45.0 * (w[k] / large_sum), 4.5)
        w['Rest'] = 100.0 - sum(w[k] for k in large)
    return {k: round(v, 2) for k, v in w.items()}


def make_fig1_three_weighting_distortion():
    """图 1：三种加权方程对同一批美股龙头的权重重塑（2026 年底公开快照）"""
    fig, ax = plt.subplots(figsize=(9.2, 5.7), dpi=300)
    fig.patch.set_facecolor('#FFFFFF')
    ax.set_facecolor('#FFFFFF')

    companies = [
        '英伟达 (NVDA)\n1拆10后单价偏低',
        '苹果 (AAPL)',
        '微软 (MSFT)',
        '卡特彼勒 (CAT)',
        '高盛 (GS)\n高单价放大权重',
    ]
    dia_w = [1.67, 4.04, 5.44, 6.88, 9.58]   # 价格加权样本 DIA
    spy_w = [5.30, 7.83, 5.38, 0.42, 0.36]   # 流通市值样本 SPY
    rsp_w = [0.20, 0.20, 0.20, 0.20, 0.20]   # 季度等权样本 RSP

    y = np.arange(len(companies))
    h = 0.25

    bars_dia = ax.barh(y + h, dia_w, height=h, color='#D97706', edgecolor='#FFFFFF', linewidth=0.6,
                       label='价格加权（道指 30 样本 DIA）')
    bars_spy = ax.barh(y, spy_w, height=h, color='#1D4ED8', edgecolor='#FFFFFF', linewidth=0.6,
                       label='流通市值加权（标普 500 样本 SPY）')
    bars_rsp = ax.barh(y - h, rsp_w, height=h, color='#64748B', edgecolor='#FFFFFF', linewidth=0.6,
                       label='季度等权（标普等权样本 RSP，重置约 0.20%）')

    for bars, txt_color in [(bars_dia, '#B45309'), (bars_spy, '#1E3A8A'), (bars_rsp, '#475569')]:
        for b in bars:
            val = b.get_width()
            ax.text(val + 0.14, b.get_y() + b.get_height() / 2, f'{val:.2f}%',
                    va='center', ha='left', fontsize=10.2, fontweight='bold', color=txt_color)

    ax.set_yticks(y)
    ax.set_yticklabels(companies, fontsize=11.0, fontweight='bold', color='#0F172A')
    ax.set_xlim(0, 12.2)
    ax.set_ylim(-0.65, 4.75)
    ax.set_xlabel('占基金净资产权重（%）', fontsize=11.5, fontweight='bold', color='#1E293B')
    ax.set_title('三种加权方程对同一批美股龙头的权重重塑（2026 年底快照）',
                 fontsize=14.4, fontweight='bold', color='#0F172A', pad=12)

    ax.grid(axis='x', linestyle='--', alpha=0.45, color='#CBD5E1')
    ax.set_axisbelow(True)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#94A3B8')
    ax.spines['bottom'].set_color('#94A3B8')
    ax.tick_params(axis='x', labelsize=10.8, colors='#334155')

    ax.legend(loc='lower right', bbox_to_anchor=(0.99, 0.02), frameon=True,
              facecolor='#F8FAFC', edgecolor='#CBD5E1', fontsize=10.0)

    callout = (
        '价格加权畸变机制：\n'
        '• 道指除数 0.168248（2026-06 调整）\n'
        '• 任一成分股涨跌 1 美元均动约 5.94 点\n'
        '• 高盛在 DIA 权重超 SPY 逾 26 倍\n'
        '• 1 拆 10 拆股机械削去九成价格权重'
    )
    ax.text(7.05, 2.38, callout, fontsize=9.8, color='#7C2D12', va='center', ha='left',
            linespacing=1.42,
            bbox=dict(boxstyle='round,pad=0.50', facecolor='#FFFBEB', edgecolor='#F59E0B', lw=1.4))

    fig.text(0.5, 0.015, '数据口径：SSGA / Invesco / StockAnalysis 2026 年 12 月公开持仓快照；RSP 为季度再平衡基准权重 0.20%。',
             ha='center', fontsize=9.4, color='#64748B')
    plt.tight_layout(rect=[0, 0.04, 1, 1])
    out = os.path.join(OUT_DIR, '02_three_weighting_distortion.png')
    plt.savefig(out, dpi=300)
    plt.close()
    print('Saved:', out)


def make_fig2_capping_old_vs_new():
    """图 2：标普行业限权算法换代——旧规“保前排、砍末位” vs. 2024 年 9 月“45% 全组等比缩容”"""
    model = {'Giant_A': 22.0, 'Giant_B': 21.5, 'Giant_C': 21.0, 'Rest': 35.5}
    legacy = cap_legacy(model)
    new_rule = cap_new_sep2024(model)

    fig, ax = plt.subplots(figsize=(9.2, 5.7), dpi=300)
    fig.patch.set_facecolor('#FFFFFF')
    ax.set_facecolor('#FFFFFF')

    cats = ['巨头 A\n（市值第 1）', '巨头 B\n（市值第 2）', '巨头 C\n（市值第 3）', '其余中小成分股\n合计']
    raw_v = [model['Giant_A'], model['Giant_B'], model['Giant_C'], model['Rest']]
    leg_v = [legacy['Giant_A'], legacy['Giant_B'], legacy['Giant_C'], legacy['Rest']]
    new_v = [new_rule['Giant_A'], new_rule['Giant_B'], new_rule['Giant_C'], new_rule['Rest']]

    x = np.arange(len(cats))
    w = 0.25

    b1 = ax.bar(x - w, raw_v, width=w, color='#94A3B8', edgecolor='#FFFFFF', linewidth=0.6,
                label='未限权自然市值（三巨头 64.5%）', zorder=2)
    b2 = ax.bar(x, leg_v, width=w, color='#DC2626', edgecolor='#FFFFFF', linewidth=0.6,
                label='旧规（2024-09 前：保前排、砍末位）', zorder=2)
    b3 = ax.bar(x + w, new_v, width=w, color='#059669', edgecolor='#FFFFFF', linewidth=0.6,
                label='新规（2024-09-23 起：45% 全组缩容）', zorder=2)

    for bars, col in [(b1, '#475569'), (b2, '#991B1B'), (b3, '#065F46')]:
        for b in bars:
            val = b.get_height()
            ax.text(b.get_x() + b.get_width() / 2, val + 0.9, f'{val:.2f}%',
                    ha='center', va='bottom', fontsize=9.8, fontweight='bold', color=col, zorder=4)

    # 左侧绿色卡片指向巨头 A 新规平滑缩容，右侧红色卡片指向巨头 C 旧规末位腰斩
    ax.annotate(
        '新规全组等比缩容：\n三巨头按组内占比合分 45.00%\n（15.35% / 15.00% / 14.65%）\n彻底消除排位翻转冲击',
        xy=(0.25, 19.2), xytext=(-0.38, 46.5),
        fontsize=9.6, fontweight='bold', color='#065F46', linespacing=1.36,
        bbox=dict(boxstyle='round,pad=0.45', facecolor='#ECFDF5', edgecolor='#10B981', lw=1.4),
        arrowprops=dict(arrowstyle='->', color='#059669', lw=2.0, connectionstyle='arc3,rad=-0.10')
    )

    ax.annotate(
        '旧规“保前排、砍末位”：\n前两名原封不动（22.0% / 21.5%）\n第 3 名仅落后 0.5% 即遭砍至 4.50%\n释放的 16.5% 全部分给中小股',
        xy=(2.00, 8.6), xytext=(1.02, 46.5),
        fontsize=9.6, fontweight='bold', color='#991B1B', linespacing=1.36,
        bbox=dict(boxstyle='round,pad=0.45', facecolor='#FEF2F2', edgecolor='#EF4444', lw=1.4),
        arrowprops=dict(arrowstyle='->', color='#DC2626', lw=2.0, connectionstyle='arc3,rad=-0.08')
    )

    ax.set_xticks(x)
    ax.set_xticklabels(cats, fontsize=11.0, fontweight='bold', color='#0F172A')
    ax.set_ylim(0, 64.5)
    ax.set_ylabel('占指数总权重（%）', fontsize=11.5, fontweight='bold', color='#1E293B')
    ax.set_title('标普行业限权算法换代：旧规“末位腰斩” vs. 2024 年 9 月“45% 等比缩容”',
                 fontsize=13.8, fontweight='bold', color='#0F172A', pad=24)

    ax.grid(axis='y', linestyle='--', alpha=0.45, color='#CBD5E1')
    ax.set_axisbelow(True)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#94A3B8')
    ax.spines['bottom'].set_color('#94A3B8')
    ax.tick_params(axis='y', labelsize=10.8, colors='#334155')

    ax.legend(loc='upper center', bbox_to_anchor=(0.5, 1.07), ncol=3, frameon=False, fontsize=9.6)

    fig.text(0.5, 0.015, '算例说明：控制变量三巨头模型（原始权重 22.0% / 21.5% / 21.0%），严格依据 S&P Select Sector 新旧方法书规则复算。',
             ha='center', fontsize=9.3, color='#64748B')
    plt.tight_layout(rect=[0, 0.04, 1, 0.96])
    out = os.path.join(OUT_DIR, '02_capping_old_vs_new.png')
    plt.savefig(out, dpi=300)
    plt.close()
    print('Saved:', out)


def verify_all_numbers():
    print('=== 第 02 讲全项算式验算 ===')
    divisor = 0.16824816528350
    pts_per_dollar = 1.0 / divisor
    print(f'[1] DJIA divisor = {divisor:.14f} -> 1 USD = {pts_per_dollar:.4f} pts (10 USD = {10*pts_per_dollar:.2f} pts)')
    print(f'    GS weight ratio DIA/SPY = {9.58 / 0.36:.2f}x; CAT weight ratio DIA/SPY = {6.88 / 0.42:.2f}x')

    spy_top5_lines = 7.83 + 5.38 + 5.30 + 4.23 + 2.98
    alphabet_spy = 2.64 + 2.12
    spy_top5_issuers = 7.83 + 5.38 + 5.30 + alphabet_spy + 4.23
    print(f'[2] SPY Top5 lines = {spy_top5_lines:.2f}%; Alphabet merged = {alphabet_spy:.2f}%; Top5 issuers = {spy_top5_issuers:.2f}%')

    xlk_top2, xlk_top5 = 16.1 + 11.1, 16.1 + 11.1 + 11.1 + 6.2 + 4.8
    xly_top2, xly_top5 = 24.0 + 17.9, 24.0 + 17.9 + 5.4 + 4.5 + 3.9
    xlc_alpha = 12.3 + 9.9
    xlc_top2, xlc_top5 = 24.4 + xlc_alpha, 24.4 + xlc_alpha + 4.9 + 4.7
    xle_top2, xle_top5 = 23.0 + 18.0, 23.0 + 18.0 + 7.0 + 4.8 + 4.6
    print(f'[3] XLK top2={xlk_top2:.1f}% top5={xlk_top5:.1f}% | XLY top2={xly_top2:.1f}% top5={xly_top5:.1f}%')
    print(f'    XLC alpha={xlc_alpha:.1f}% top2={xlc_top2:.1f}% top5={xlc_top5:.1f}% | XLE top2={xle_top2:.1f}% top5={xle_top5:.1f}%')

    m3 = {'Giant_A': 22.0, 'Giant_B': 21.5, 'Giant_C': 21.0, 'Rest': 35.5}
    leg = cap_legacy(m3)
    new = cap_new_sep2024(m3)
    print(f'[4] Model3 Raw: {m3} (sum top3 = {22.0+21.5+21.0:.2f}%)')
    print(f'    Legacy    : {leg} (sum >4.8% = {leg["Giant_A"]+leg["Giant_B"]:.2f}%)')
    print(f'    New 2024-9: {new} (sum top3 = {new["Giant_A"]+new["Giant_B"]+new["Giant_C"]:.2f}%)')

    p_before = {'X': 500.0, 'Y': 300.0, 'Z': 200.0}
    mcap = {'X': 1000.0, 'Y': 1500.0, 'Z': 4000.0}
    p_after = {'X': 50.0, 'Y': 300.0, 'Z': 200.0}
    print(f'[5] Ex1 Price weights before: { {k: round(v/sum(p_before.values())*100, 2) for k, v in p_before.items()} }')
    print(f'    Ex1 Price weights after : { {k: round(v/sum(p_after.values())*100, 2) for k, v in p_after.items()} }')
    print(f'    Ex1 MCap weights (same) : { {k: round(v/sum(mcap.values())*100, 2) for k, v in mcap.items()} }')
    print(f'    Ex1 Divisor ratio       : {sum(p_after.values()) / sum(p_before.values()):.4f}')

    ex2 = {'A': 20.0, 'B': 16.0, 'C': 12.0, 'D': 6.0, 'Rest': 46.0}
    ex2_leg = cap_legacy(ex2)
    ex2_new = cap_new_sep2024(ex2)
    print(f'[6] Ex2 Raw   : {ex2} (sum >4.8% = 54.00%)')
    print(f'    Ex2 Legacy: {ex2_leg} (sum >4.8% = {ex2_leg["A"]+ex2_leg["B"]+ex2_leg["C"]:.2f}%)')
    print(f'    Ex2 New   : {ex2_new} (sum >4.8% = {ex2_new["A"]+ex2_new["B"]+ex2_new["C"]+ex2_new["D"]:.2f}%)')


if __name__ == '__main__':
    verify_all_numbers()
    make_fig1_three_weighting_distortion()
    make_fig2_capping_old_vs_new()
