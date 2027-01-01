"""第 03 讲《核心宽基底仓选型：现货派 vs. 期权派的分流》：手机端单图大字号制图与全项算式验算脚本"""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams['font.sans-serif'] = ['STHeiti', 'PingFang HK', 'Arial Unicode MS', 'sans-serif']
plt.rcParams['axes.unicode_minus'] = False

OUT_DIR = '/Users/siyi/Documents/code/investment-research/articles/us_etf_options_guide/assets'
os.makedirs(OUT_DIR, exist_ok=True)


def verify_all_calculations():
    """复算正文、表 1、表 2、静默附注与文末 4 道自测练习的全部量化结果"""
    print("=" * 72)
    print("第 03 讲《核心宽基底仓选型：现货派 vs. 期权派的分流》全项算式验算")
    print("=" * 72)

    P = 100_000.0
    r_gross = 0.10

    # 1. 同源宽基持有成本差（对齐第 01 讲口径：SPY UIT 现金拖累 = 1.3% * (1.5/12) * 10% = 0.01625%）
    drag_spym = 0.0002
    drag_voo = 0.0003
    drag_spy = 0.000945 + 0.013 * (1.5 / 12.0) * r_gross  # 0.0011075 = 11.075 bps

    drag_qqqm = 0.0015
    drag_qqq = 0.0018  # 2025-12-22 转制为开放式 RIC 后无 UIT 现金拖累，仅剩 3 bps 费率差

    drag_ijr = 0.0006
    drag_iwm = 0.0019  # 两者均为开放式 RIC，纯费率差 13 bps

    pairs = [
        ("标普 500：SPYM (0.02% RIC) vs SPY (0.0945% UIT+现金拖累)", drag_spym, drag_spy),
        ("标普 500：VOO/IVV (0.03% RIC) vs SPY (0.0945% UIT+现金拖累)", drag_voo, drag_spy),
        ("纳指 100：QQQM (0.15% RIC) vs QQQ (0.18% 转制后 RIC)", drag_qqqm, drag_qqq),
        ("小盘股纯费率项：IJR (0.06% RIC) vs IWM (0.19% RIC)", drag_ijr, drag_iwm),
    ]

    print("\n【1. 10 万美元本金、10% 基准年化总回报下的持有复利终值差】")
    for name, d_low, d_high in pairs:
        gap_bps = (d_high - d_low) * 10000
        d45 = P * ((1 + r_gross - d_low) ** (45 / 365) - (1 + r_gross - d_high) ** (45 / 365))
        d1 = P * ((1 + r_gross - d_low) ** 1 - (1 + r_gross - d_high) ** 1)
        d10 = P * ((1 + r_gross - d_low) ** 10 - (1 + r_gross - d_high) ** 10)
        d20 = P * ((1 + r_gross - d_low) ** 20 - (1 + r_gross - d_high) ** 20)
        print(f"  {name}")
        print(f"    年化总成本差 = {gap_bps:.2f} bps | 45天 = {d45:.1f} 美元 | 1年 = {d1:.1f} 美元 | 10年 = {d10:,.0f} 美元 | 20年 = {d20:,.0f} 美元")

    # 2. 双腿垂直价差往返 4 次跨越盘口滑点与盈亏平衡频次
    print("\n【2. 1 套标准双腿垂直价差（100 股乘数，进出 4 腿各吃半价差）滑点与盈亏平衡】")
    spread_tight = 0.015   # SPY / QQQ / IWM 单腿 0.01~0.02 美元中值
    spread_wide = 0.25     # 稀疏底仓期权链单腿 0.15~0.35 美元中值
    slip_tight = 200 * spread_tight  # 4 * 0.5 * spread * 100
    slip_wide = 200 * spread_wide
    extra_slip = slip_wide - slip_tight

    voo_1y_save = P * (drag_spy - drag_voo)
    spym_1y_save = P * (drag_spy - drag_spym)
    qqqm_1y_save = P * (drag_qqq - drag_qqqm)
    ijr_1y_fee_save = P * (drag_iwm - drag_ijr)

    print(f"  高流动性链（单腿 0.015 美元）：往返滑点 = {slip_tight:.2f} 美元/套（区间 0.01~0.02 -> 2~4 美元/套）")
    print(f"  稀疏底仓链（单腿 0.250 美元）：往返滑点 = {slip_wide:.2f} 美元/套（区间 0.15~0.35 -> 30~70 美元/套）")
    print(f"  单次往返多亏滑点 = {extra_slip:.2f} 美元/套")
    print(f"  VOO 相对 SPY 首年省 {voo_1y_save:.2f} 美元 -> 盈亏平衡交易频次 = {voo_1y_save / extra_slip:.2f} 次/年")
    print(f"  SPYM 相对 SPY 首年省 {spym_1y_save:.2f} 美元 -> 盈亏平衡交易频次 = {spym_1y_save / extra_slip:.2f} 次/年")
    print(f"  QQQM 相对 QQQ 首年省 {qqqm_1y_save:.2f} 美元 -> 盈亏平衡交易频次 = {qqqm_1y_save / extra_slip:.2f} 次/年")
    print(f"  IJR 相对 IWM 首年纯费率省 {ijr_1y_fee_save:.2f} 美元 -> 盈亏平衡交易频次 = {ijr_1y_fee_save / extra_slip:.2f} 次/年")

    # 3. 10 万美元标普宽基三大方案在 0 / 2 / 6 / 12 次/年下的年化总摩擦
    print("\n【3. 图 2 三方案年化总摩擦（美元/年，10 万美元标普底仓 + 每次 1 套双腿价差）】")
    fee_voo_1y = P * drag_voo       # 30.00
    fee_spy_1y = P * drag_spy       # 110.75
    for n in [0, 1, 2, 6, 12]:
        c_decoupled = fee_voo_1y + slip_tight * n
        c_coupled = fee_spy_1y + slip_tight * n
        c_mismatch = fee_voo_1y + slip_wide * n
        print(f"  n = {n:2d} 次/年 | 解耦(VOO+SPY链) = {c_decoupled:6.1f} | 耦合(SPY+SPY链) = {c_coupled:6.1f} | 错配(VOO+稀疏链) = {c_mismatch:6.1f}")
    n_cross = (fee_spy_1y - fee_voo_1y) / (slip_wide - slip_tight)
    y_cross = fee_voo_1y + slip_wide * n_cross
    print(f"  错配线与耦合线精确交叉点：n* = {n_cross:.2f} 次/年，年化总摩擦 = {y_cross:.1f} 美元/年")

    # 4. 小盘股 IJR vs IWM 二十年结构性复利差距（2006–2026 实盘年化中枢 9.2% vs 8.0%）
    print("\n【4. 小盘股 IJR (9.2% 年化中枢) vs IWM (8.0% 年化中枢) 二十年复利终值】")
    v_ijr_20 = P * (1.092 ** 20)
    v_iwm_20 = P * (1.080 ** 20)
    print(f"  IJR 20 年终值 = {v_ijr_20:,.0f} 美元（约 {v_ijr_20 / 10000:.2f} 万美元）")
    print(f"  IWM 20 年终值 = {v_iwm_20:,.0f} 美元（约 {v_iwm_20 / 10000:.2f} 万美元）")
    print(f"  20 年质量+费率复利差额 = {v_ijr_20 - v_iwm_20:,.0f} 美元（约 {(v_ijr_20 - v_iwm_20) / 10000:.2f} 万美元）")

    # 5. 练习题专项复算
    print("\n【5. 文末自测练习题专项核对】")
    # 题 1：20 万美元本金，SPYM (0.02%) vs SPY (11.075 bps) 20 年复利差；若单腿 0.30 美元宽价差 vs 0.015 美元窄价差做 4 次双腿价差
    p_ex1 = 200_000.0
    diff_ex1_20y = p_ex1 * ((1 + 0.10 - drag_spym) ** 20 - (1 + 0.10 - drag_spy) ** 20)
    save_ex1_1y = p_ex1 * (drag_spy - drag_spym)
    slip_wide_ex1 = 200 * 0.30
    slip_tight_ex1 = 200 * 0.015
    net_ex1_4rolls = 4 * (slip_wide_ex1 - slip_tight_ex1)
    print(f"  题 1：20 万美元 SPYM vs SPY -> 20年多留 {diff_ex1_20y:,.0f} 美元；首年省 {save_ex1_1y:.1f} 美元")
    print(f"        单腿 0.30 vs 0.015 -> 单套往返滑点 {slip_wide_ex1:.1f} vs {slip_tight_ex1:.1f} 美元，4次多亏 {net_ex1_4rolls:.1f} 美元（盈亏平衡 {save_ex1_1y / (slip_wide_ex1 - slip_tight_ex1):.2f} 次/年）")

    # 题 2：50% VOO + 50% VTI（设标普 500 占 VTI 88.5%）的真实标普 500 暴露 vs 85% VOO + 15% IJR 的加权费率
    sp500_in_mix = 0.50 * 1.00 + 0.50 * 0.885
    fee_voo_ijr = 0.85 * 0.03 + 0.15 * 0.06
    fee_voo_iwm = 0.85 * 0.03 + 0.15 * 0.19
    print(f"  题 2：50% VOO + 50% VTI 真实标普 500 权重 = {sp500_in_mix * 100:.2f}%（中小微盘仅 {(1 - sp500_in_mix) * 100:.2f}%）")
    print(f"        85% VOO + 15% IJR 综合年费率 = {fee_voo_ijr:.4f}% vs 85% VOO + 15% IWM = {fee_voo_iwm:.4f}%（省 {(fee_voo_iwm - fee_voo_ijr) * 100:.2f} bps）")

    # 题 3：100 股 QQQ (按 660 美元 = 6.6 万美元) 相对 QQQM 每年 3 bps 费率差
    cap_100qqq = 66_000.0
    qqq_100_extra_1y = cap_100qqq * (0.0018 - 0.0015)
    print(f"  题 3：100 股 QQQ（约 6.6 万美元）每年仅比 QQQM 多付 {qqq_100_extra_1y:.2f} 美元管理费")

    # 题 4：IJR 15 万美元 20 年 9.2% vs IWM 8.0%
    p_ex4 = 150_000.0
    gap_ex4 = p_ex4 * (1.092 ** 20 - 1.080 ** 20)
    print(f"  题 4：15 万美元 IJR (9.2%) vs IWM (8.0%) 20 年终值差 = {gap_ex4:,.0f} 美元（{p_ex4 * 1.092 ** 20 / 10000:.2f} 万 vs {p_ex4 * 1.080 ** 20 / 10000:.2f} 万）")


def make_fig1_aum_vs_options_oi():
    """图 1：现货规模反超 vs. 期权盘口断层——九大核心宽基 ETF 的“赢家通吃”格局（2026 年 12 月快照）"""
    fig, ax = plt.subplots(figsize=(9.2, 6.0), dpi=300)
    fig.patch.set_facecolor('#FFFFFF')
    ax.set_facecolor('#FFFFFF')

    # 从下到上排列（反转后顶部为标普 500 组，底部为小盘股组）
    items = [
        # (标签, 期权OI估算中枢[张], 类型, 右侧完整标注)
        ('IJR\n(标普小盘 600)', 8_000, 'spot', '< 1 万张（日均 <500 张）｜ 现货 1,000 亿美元（反超 IWM）'),
        ('IWM\n(罗素 2000)', 7_850_000, 'opt', '约 785 万张 ｜ 现货 720 亿美元 (0.19%)'),
        ('QQQM\n(纳指 100 低费版)', 62_500, 'spot', '约 6.3 万张（~0.5%）｜ 现货 1,136 亿美元 (0.15%)'),
        ('QQQ\n(纳指 100 旗舰)', 12_300_000, 'opt', '约 1,230 万张 ｜ 现货 4,710 亿美元 (0.18%)'),
        ('IVV\n(标普 500 贝莱德)', 35_000, 'spot', '< 10 万张（日均 ~620 张）｜ 现货 8,651 亿美元 (0.03%)'),
        ('VTI\n(美股全市场)', 43_500, 'spot', '约 4.4 万张 ｜ 现货 6,830 亿美元 (0.03%)'),
        ('SPYM\n(原 SPLG · 标普)', 67_600, 'spot', '约 6.8 万张 ｜ 现货 1,934 亿美元 (0.02%)'),
        ('VOO\n(标普 500 先锋)', 137_000, 'spot', '约 13.7 万张（<1%）｜ 现货 1.07 万亿美元（全场最大）'),
        ('SPY\n(标普 500 旗舰)', 15_250_000, 'opt', '约 1,525 万张 ｜ 现货 7,793 亿美元 (0.0945%)'),
    ]

    # 加入组间微距以清晰区分三大宽基家族
    y_pos = np.array([0.0, 0.95, 2.35, 3.30, 4.70, 5.62, 6.54, 7.46, 8.38])
    labels = [x[0] for x in items]
    ois = [x[1] for x in items]
    kinds = [x[2] for x in items]
    annots = [x[3] for x in items]

    colors = ['#D97706' if k == 'opt' else '#3B82F6' for k in kinds]
    bar_h = 0.64

    bars = ax.barh(y_pos, ois, height=bar_h, color=colors, edgecolor='#FFFFFF', linewidth=0.8, zorder=4)

    # 组间分割虚线与右侧分组小标（置于各组较短蓝条右侧的宽敞空白区，零碰撞）
    ax.axhline(1.65, color='#CBD5E1', linestyle='--', linewidth=1.1, zorder=2)
    ax.axhline(4.00, color='#CBD5E1', linestyle='--', linewidth=1.1, zorder=2)

    ax.text(1.45e10, 5.15, '标普 500 与全市场', ha='right', va='center', fontsize=9.6, fontweight='bold',
            color='#475569', bbox=dict(boxstyle='round,pad=0.25', fc='#F1F5F9', ec='#CBD5E1', lw=0.8))
    ax.text(1.45e10, 2.35, '纳斯达克 100', ha='right', va='center', fontsize=9.6, fontweight='bold',
            color='#475569', bbox=dict(boxstyle='round,pad=0.25', fc='#F1F5F9', ec='#CBD5E1', lw=0.8))
    ax.text(1.45e10, 0.00, '美国小盘股', ha='right', va='center', fontsize=9.6, fontweight='bold',
            color='#475569', bbox=dict(boxstyle='round,pad=0.25', fc='#F1F5F9', ec='#CBD5E1', lw=0.8))

    # 右侧数据标注（对数坐标下按乘数偏移，保持整齐间距且绝不越界）
    for b, oi, kind, text in zip(bars, ois, kinds, annots):
        txt_color = '#B45309' if kind == 'opt' else '#1E3A8A'
        ax.text(oi * 1.25, b.get_y() + b.get_height() / 2, text,
                va='center', ha='left', fontsize=9.4, fontweight='bold', color=txt_color, zorder=5)

    ax.set_xscale('log')
    ax.set_xlim(3_000, 1.8e10)
    ax.set_ylim(-0.65, 9.15)
    ax.set_yticks(y_pos)
    ax.set_yticklabels(labels, fontsize=9.8, fontweight='bold', color='#0F172A')

    ax.set_xticks([1e4, 1e5, 1e6, 1e7])
    ax.set_xticklabels(['1 万张', '10 万张', '100 万张', '1,000 万张'], fontsize=10.5, color='#334155')
    ax.set_xlabel('期权总未平仓合约规模（张，对数坐标：每向右一格放大 10 倍）', fontsize=11.0, color='#334155', labelpad=8)

    # 自定义图例置顶
    from matplotlib.patches import Patch
    legend_handles = [
        Patch(facecolor='#D97706', edgecolor='#FFFFFF', label='期权流动性核心主力（SPY / QQQ / IWM，盘口常年 1~2 美分）'),
        Patch(facecolor='#3B82F6', edgecolor='#FFFFFF', label='低费率现货底仓主力（现货规模可破万亿，期权 OI 却不足前者 1%）'),
    ]
    ax.legend(handles=legend_handles, loc='upper center', bbox_to_anchor=(0.48, 1.12),
              ncol=1, frameon=True, facecolor='#F8FAFC', edgecolor='#E2E8F0', fontsize=9.8)

    ax.set_title('现货规模反超 vs. 期权盘口断层：九只核心宽基的“赢家通吃”格局',
                 fontsize=14.2, fontweight='bold', color='#0F172A', pad=52)

    ax.grid(True, axis='x', linestyle=':', alpha=0.5, color='#94A3B8', zorder=1)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

    fig.text(0.5, 0.015,
             '数据口径：Vanguard / SSGA / iShares / Invesco / ETFDB 及 OptionCharts / MarketChameleon 2026 年 12 月公开快照（IVV/IJR 为量级示意）',
             ha='center', fontsize=8.8, color='#64748B')
    plt.tight_layout(rect=[0, 0.035, 1, 0.98])
    out = os.path.join(OUT_DIR, '03_aum_vs_options_oi_chasm.png')
    plt.savefig(out, dpi=300)
    plt.close()
    print('Saved:', out)


def make_fig2_slippage_vs_fee_breakeven():
    """图 2：省费率 vs. 赔滑点——10 万美元标普宽基组合在不同期权交易频次下的年化总摩擦"""
    fig, ax = plt.subplots(figsize=(9.2, 5.6), dpi=300)
    fig.patch.set_facecolor('#FFFFFF')
    ax.set_facecolor('#FFFFFF')

    n = np.arange(0, 13)
    fee_voo = 30.00      # 10 万美元 * 0.03%
    fee_spy = 110.75     # 10 万美元 * (0.0945% + 0.01625% UIT 现金拖累)
    slip_tight = 3.00    # SPY 链单腿 0.015 美元 * 200
    slip_wide = 50.00    # 稀疏底仓链单腿 0.25 美元 * 200

    c_decoupled = fee_voo + slip_tight * n
    c_coupled = fee_spy + slip_tight * n
    c_mismatch = fee_voo + slip_wide * n

    # 交叉点：错配线反超全仓 SPY 耦合线
    n_cross = (fee_spy - fee_voo) / (slip_wide - slip_tight)  # 1.718
    y_cross = fee_voo + slip_wide * n_cross                   # 115.9

    # 背景区隔阴影
    ax.axvspan(-0.3, 1.72, color='#ECFDF5', alpha=0.55, zorder=1)
    ax.axvspan(1.72, 12.5, color='#FEF2F2', alpha=0.32, zorder=1)

    ax.plot(n, c_mismatch, color='#DC2626', lw=2.8, marker='o', markersize=5.5, zorder=5,
            label='错配陷阱：VOO 现货 ＋ 直接在稀疏期权链做价差（单次滑点 50 美元）')
    ax.plot(n, c_coupled, color='#1D4ED8', lw=2.5, linestyle='--', marker='s', markersize=5.0, zorder=4,
            label='耦合方案：全仓 SPY 现货（含 UIT 拖累）＋ SPY 期权链（单次 3 美元）')
    ax.plot(n, c_decoupled, color='#059669', lw=3.0, marker='^', markersize=5.8, zorder=6,
            label='解耦最优解：VOO 现货底仓 ＋ SPY 期权链执行（单次滑点 3 美元）')

    # 高亮交叉点与端点
    ax.scatter([n_cross], [y_cross], color='#991B1B', s=75, zorder=7, edgecolor='#FFFFFF', linewidth=1.2)
    ax.axvline(n_cross, color='#991B1B', linestyle=':', lw=1.3, alpha=0.75, zorder=3)

    # 标注 1：交叉点（左上高空区，彻底远离红色斜线，零遮挡）
    ax.annotate('盈亏平衡点：仅 1.7 次/年！\n全年做满 2 次稀疏链双腿价差，\n多赔的 94 美元滑点即亏光整年省下的 81 美元管理费',
                xy=(n_cross, y_cross), xytext=(1.95, 515),
                fontsize=9.9, fontweight='bold', color='#991B1B',
                arrowprops=dict(arrowstyle='->', color='#DC2626', lw=1.8, connectionstyle='arc3,rad=0.16'),
                bbox=dict(boxstyle='round,pad=0.40', fc='#FEF2F2', ec='#FCA5A5', lw=1.3), zorder=8)

    # 标注 2：右端 12 次/年数值标签
    ax.text(12.18, c_mismatch[-1], f'{c_mismatch[-1]:.0f} 美元/年', va='center', ha='left',
            fontsize=10.4, fontweight='bold', color='#DC2626')
    ax.text(12.18, c_coupled[-1] + 6, f'{c_coupled[-1]:.0f} 美元/年', va='center', ha='left',
            fontsize=10.2, fontweight='bold', color='#1D4ED8')
    ax.text(12.18, c_decoupled[-1] - 4, f'{c_decoupled[-1]:.0f} 美元/年', va='center', ha='left',
            fontsize=10.4, fontweight='bold', color='#047857')

    # 标注 3：右侧解耦优势说明框（放在空白中右下方，彻底远离红线点位，零遮挡）
    ax.annotate('月度滚动（12 次/年）对比：\n解耦方案比稀疏链错配\n每年少损 564 美元！',
                xy=(10.2, c_decoupled[10]), xytext=(6.65, 210),
                fontsize=10.0, fontweight='bold', color='#065F46',
                arrowprops=dict(arrowstyle='->', color='#059669', lw=1.8, connectionstyle='arc3,rad=-0.12'),
                bbox=dict(boxstyle='round,pad=0.38', fc='#ECFDF5', ec='#6EE7B7', lw=1.3), zorder=8)

    # 起点 0 次标签（上下分开，零碰线）
    ax.text(0.05, 134, 'SPY 111 美元', fontsize=9.3, fontweight='bold', color='#1D4ED8')
    ax.text(0.15, -24, 'VOO 30 美元', fontsize=9.3, fontweight='bold', color='#047857')

    ax.set_title('省费率 vs. 赔滑点：10 万美元标普组合的年化总摩擦曲线',
                 fontsize=14.4, fontweight='bold', color='#0F172A', pad=52)
    ax.set_xlabel('每年滚动交易 1 套双腿垂直价差的往返次数（0 ＝ 纯现货长持，12 ＝ 月度滚动）',
                  fontsize=10.8, color='#334155', labelpad=7)
    ax.set_ylabel('年化总摩擦成本（美元 / 年，管理费 ＋ 滑点）', fontsize=11.0, color='#334155')

    ax.set_xticks([0, 2, 4, 6, 8, 10, 12])
    ax.set_xticklabels(['0 次\n(纯现货)', '2 次', '4 次\n(季度)', '6 次\n(双月)', '8 次', '10 次', '12 次\n(月度)'],
                       fontsize=10.2, color='#1E293B')
    ax.set_xlim(-0.35, 14.0)
    ax.set_ylim(-42, 710)
    ax.tick_params(axis='y', labelsize=10.5)

    ax.legend(loc='upper center', bbox_to_anchor=(0.49, 1.15), ncol=1,
              frameon=True, facecolor='#F8FAFC', edgecolor='#E2E8F0', fontsize=9.5)

    ax.grid(True, linestyle='--', alpha=0.38, color='#94A3B8', zorder=2)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

    fig.text(0.5, 0.015,
             '测算口径：10 万美元标普底仓（VOO 0.03% vs SPY 0.0945%＋1.63 bps UIT 现金拖累）；1 套双腿价差进出 4 腿各吃半价差（SPY 0.015 美元 vs 稀疏链 0.25 美元）',
             ha='center', fontsize=8.7, color='#64748B')
    plt.tight_layout(rect=[0, 0.035, 1, 0.98])
    out = os.path.join(OUT_DIR, '03_slippage_vs_fee_breakeven.png')
    plt.savefig(out, dpi=300)
    plt.close()
    print('Saved:', out)


if __name__ == '__main__':
    verify_all_calculations()
    make_fig1_aum_vs_options_oi()
    make_fig2_slippage_vs_fee_breakeven()
