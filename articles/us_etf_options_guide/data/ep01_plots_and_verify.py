"""第 01 讲《ETF 一二级市场机器与四大法律外壳》：手机端单图大字号制图与全项算式验算脚本"""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import numpy as np

plt.rcParams['font.sans-serif'] = ['STHeiti', 'PingFang HK', 'Arial Unicode MS', 'sans-serif']
plt.rcParams['axes.unicode_minus'] = False

OUT_DIR = '/Users/siyi/Documents/code/investment-research/articles/us_etf_options_guide/assets'
os.makedirs(OUT_DIR, exist_ok=True)


def make_fig1_ap_arbitrage():
    """图 1：一二级市场联动——授权参与人（AP）50,000 份实物申赎双向套利机制"""
    fig, ax = plt.subplots(figsize=(9.2, 5.8), dpi=300)
    fig.patch.set_facecolor('#FFFFFF')
    ax.set_facecolor('#FFFFFF')
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis('off')

    ax.text(5.0, 9.52, '一二级市场联动：授权参与人（AP）实物申赎套利机制',
            ha='center', va='center', fontsize=15.0, fontweight='bold', color='#0F172A')

    def draw_box(x, y, w, h, title, subtitle, fc, ec, title_color):
        box = FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.16,rounding_size=0.22',
                             facecolor=fc, edgecolor=ec, linewidth=2.2)
        ax.add_patch(box)
        ax.text(x + w / 2, y + h * 0.67, title, ha='center', va='center',
                fontsize=12.4, fontweight='bold', color=title_color)
        ax.text(x + w / 2, y + h * 0.27, subtitle, ha='center', va='center',
                fontsize=10.6, color='#334155')

    # 三个核心主体盒子（居中排布）
    draw_box(0.28, 3.80, 2.74, 2.25, 'ETF 发行商\n（一级市场）', '按 50,000 份标准篮子\n大宗实物申购 / 赎回',
             '#EFF6FF', '#2563EB', '#1E3A8A')
    draw_box(3.63, 3.80, 2.74, 2.25, '授权参与人 (AP)\n做市商 / 大投行', '唯一横跨一二级市场的\n套利与流动性搬运中枢',
             '#FEF3C7', '#D97706', '#92400E')
    draw_box(6.98, 3.80, 2.74, 2.25, '二级市场交易所\n（个人与机构）', '1 股起实时撮合交易\n形成二级市场盘口价',
             '#ECFDF5', '#059669', '#065F46')

    # 上方通路：溢价实物申购
    ax.add_patch(FancyBboxPatch((0.28, 6.68), 9.44, 2.25, boxstyle='round,pad=0.10,rounding_size=0.18',
                                facecolor='#FFF7ED', edgecolor='#FB923C', linewidth=1.6, linestyle='--'))
    ax.text(5.0, 8.60, '情景 A：ETF 溢价突破上沿（市价 > 净值 + 摩擦）→ 触发【实物申购】',
            ha='center', va='center', fontsize=11.6, fontweight='bold', color='#C2410C')
    ax.annotate('', xy=(2.85, 7.62), xytext=(4.85, 7.62),
                arrowprops=dict(arrowstyle='->', color='#EA580C', lw=2.5))
    ax.text(3.85, 7.98, '① 买齐一篮子股票交付换新份额', ha='center', va='center', fontsize=10.6, fontweight='bold', color='#9A3412')
    ax.annotate('', xy=(7.20, 7.62), xytext=(5.20, 7.62),
                arrowprops=dict(arrowstyle='->', color='#EA580C', lw=2.5))
    ax.text(6.20, 7.98, '② 在交易所卖出压低市价收敛', ha='center', va='center', fontsize=10.6, fontweight='bold', color='#9A3412')
    ax.text(5.0, 7.04, '算账样本：50,000 份 @ 500 美元溢价 +10 bps，扣 2.6 bps 摩擦净赚 18,500 美元',
            ha='center', va='center', fontsize=10.4, fontweight='bold', color='#7C2D12')

    # 下方通路：折价实物赎回
    ax.add_patch(FancyBboxPatch((0.28, 0.88), 9.44, 2.25, boxstyle='round,pad=0.10,rounding_size=0.18',
                                facecolor='#F0F9FF', edgecolor='#38BDF8', linewidth=1.6, linestyle='--'))
    ax.text(5.0, 2.80, '情景 B：ETF 折价跌破下沿（市价 < 净值 − 摩擦）→ 触发【实物赎回】',
            ha='center', va='center', fontsize=11.6, fontweight='bold', color='#0369A1')
    ax.annotate('', xy=(5.20, 1.82), xytext=(7.20, 1.82),
                arrowprops=dict(arrowstyle='->', color='#0284C7', lw=2.5))
    ax.text(6.20, 2.18, '① 扫货买入折价 ETF 托举市价', ha='center', va='center', fontsize=10.6, fontweight='bold', color='#075985')
    ax.annotate('', xy=(2.85, 1.82), xytext=(4.85, 1.82),
                arrowprops=dict(arrowstyle='->', color='#0284C7', lw=2.5))
    ax.text(3.85, 2.18, '② 交还注销换回低税基股票卖出', ha='center', va='center', fontsize=10.6, fontweight='bold', color='#075985')
    ax.text(5.0, 1.24, '税效核心：依据 IRC § 852(b)(6) 与 Rule 6c-11，实物交割不触发基金层资本利得税',
            ha='center', va='center', fontsize=10.3, fontweight='bold', color='#0C4A6E')

    # 垂直连线
    for x_pos in [1.65, 5.0, 8.35]:
        ax.plot([x_pos, x_pos], [6.08, 6.66], color='#94A3B8', lw=1.6, linestyle=':')
        ax.plot([x_pos, x_pos], [3.16, 3.76], color='#94A3B8', lw=1.6, linestyle=':')

    fig.text(0.5, 0.02, '机制依据：SEC Rule 6c-11（17 CFR § 270.6c-11）、IRC § 852(b)(6) 及 SPY / VOO 官方招募说明书',
             ha='center', fontsize=9.8, color='#64748B')
    plt.tight_layout(rect=[0, 0.04, 1, 1])
    out = os.path.join(OUT_DIR, '01_ap_arbitrage_flow.png')
    plt.savefig(out, dpi=300)
    plt.close()
    print('Saved:', out)


def make_fig2_lqd_stress_band():
    """图 2：无套利走廊撕裂实录——常态宽基 vs. 2020 年 3 月 LQD 折价与反转"""
    fig, ax = plt.subplots(figsize=(9.2, 5.4), dpi=300)
    fig.patch.set_facecolor('#FFFFFF')
    ax.set_facecolor('#FFFFFF')

    t = np.linspace(0, 10, 260)
    rng = np.random.default_rng(42)
    normal_prem = np.clip(0.02 * np.sin(2.8 * t) + 0.01 * rng.standard_normal(len(t)), -0.05, 0.05)

    stress_curve = np.zeros_like(t)
    for i, x_val in enumerate(t):
        if x_val < 2.6:
            stress_curve[i] = 0.05 * np.sin(3 * x_val)
        elif x_val < 4.9:
            u = (x_val - 2.6) / 2.3
            stress_curve[i] = -5.35 * (np.sin(u * np.pi / 2) ** 1.25)
        elif x_val < 5.9:
            stress_curve[i] = -5.0 - 0.35 * np.cos((x_val - 4.9) * np.pi)
        elif x_val < 7.1:
            u = (x_val - 5.9) / 1.2
            stress_curve[i] = -5.0 + 10.0 * (u ** 1.2)
        else:
            stress_curve[i] = 5.0 * np.exp(-1.5 * (x_val - 7.1))
    stress_curve += np.where((t >= 2.6) & (t <= 8.5), 0.06 * rng.standard_normal(len(t)), 0.02 * rng.standard_normal(len(t)))

    band_hi = np.where((t >= 2.6) & (t <= 8.5), 0.16 + 5.25 * np.exp(-((t - 5.7) ** 2) / 3.8), 0.16)
    band_lo = -np.where((t >= 2.6) & (t <= 8.5), 0.16 + 5.55 * np.exp(-((t - 5.4) ** 2) / 3.5), 0.16)

    ax.fill_between(t, band_lo, band_hi, color='#FEE2E2', alpha=0.58,
                    label='压力态套利走廊骤宽（OTC 债市冻结，现货摩擦飙升）')
    ax.fill_between(t, -0.24, 0.24, color='#DCFCE7', alpha=0.92,
                    label='常态美股宽基走廊（如 SPY / VOO，约 ±2~5 bps）')
    ax.axhline(0, color='#0F172A', lw=1.2, linestyle='--')
    ax.plot(t, normal_prem, color='#059669', lw=2.3, label='常态高流动性美股 ETF 偏离')
    ax.plot(t, stress_curve, color='#DC2626', lw=2.6, label='2020 年 3 月 LQD 折溢价演变路径示意')

    ax.scatter([4.9, 7.1], [-5.35, 5.0], color='#991B1B', s=58, zorder=6)

    ax.annotate('3/12 收盘折价 −5.0%\n危机峰值约 −5.35%\n（陈旧 NAV 滞后于真实清算价）',
                xy=(4.9, -5.35), xytext=(0.25, -5.55),
                fontsize=11.0, fontweight='bold', color='#991B1B',
                arrowprops=dict(arrowstyle='->', color='#DC2626', lw=1.8),
                bbox=dict(boxstyle='round,pad=0.38', fc='#FEF2F2', ec='#FCA5A5', lw=1.3))

    ax.annotate('3/23 美联储宣布 PMCCF / SMCCF\n3/25 LQD 急反转至约 +5.0% 溢价\n随后债市解冻，价差快速收敛',
                xy=(7.1, 5.0), xytext=(1.75, 1.35),
                fontsize=10.8, fontweight='bold', color='#065F46',
                arrowprops=dict(arrowstyle='->', color='#059669', lw=1.8),
                bbox=dict(boxstyle='round,pad=0.38', fc='#ECFDF5', ec='#6EE7B7', lw=1.3))

    ax.set_title('无套利走廊撕裂实录：常态美股宽基 vs. 2020 年 3 月 LQD 脱锚',
                 fontsize=14.6, fontweight='bold', color='#0F172A', pad=14)
    ax.set_ylabel('二级市场价格相对 NAV 偏离 (%)', fontsize=12.0, color='#334155')
    ax.set_xticks([1.3, 5.1, 7.1, 9.1])
    ax.set_xticklabels(['常态流动性', '3/12–3/20\n债市冻结', '3/23–3/25\n联储托底', '4 月后\n收敛回归'], fontsize=11.5, color='#1E293B')
    ax.tick_params(axis='y', labelsize=11.5)
    ax.set_ylim(-6.8, 7.8)
    ax.set_xlim(0, 10)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.grid(True, linestyle='--', alpha=0.35, color='#94A3B8')
    ax.legend(loc='upper left', frameon=True, facecolor='#FFFFFF', edgecolor='#E2E8F0', fontsize=10.0)

    fig.text(0.5, 0.018, '数据与事件依据：SEC 2020 年信用市场压力报告、MSRB / ICE 极值监测及美联储 PDCF / SMCCF 公告（路径为机制轮廓示意）',
             ha='center', fontsize=9.6, color='#64748B')
    plt.tight_layout(rect=[0, 0.04, 1, 1])
    out = os.path.join(OUT_DIR, '01_lqd_2020_stress_band.png')
    plt.savefig(out, dpi=300)
    plt.close()
    print('Saved:', out)


def make_fig3_shell_compounding_drag():
    """图 3（画法 A）：同指数老式 UIT vs. 开放式 RIC 随持有时间放大的累计成本剪刀差曲线"""
    fig, ax = plt.subplots(figsize=(9.2, 5.5), dpi=300)
    fig.patch.set_facecolor('#FFFFFF')
    ax.set_facecolor('#FFFFFF')

    P, r_gross = 100_000.0, 0.10
    # 标普 500 同源对比：VOO (0.03%) vs SPY (0.0945% + 1.3% * 0.125 * 10% = 0.11075%)
    drag_voo = 0.0003
    drag_spy = 0.000945 + 0.013 * (1.5 / 12) * r_gross
    # 纳指 100 同源对比：QQQ 转制后 (0.18%) vs 转制前 (0.20% + 0.6% * 0.125 * 10% = 0.2075%)
    drag_qqq_new = 0.0018
    drag_qqq_old = 0.0020 + 0.006 * (1.5 / 12) * r_gross

    t_grid = np.linspace(45 / 365, 20.0, 300)
    diff_sp = P * ((1 + r_gross - drag_voo) ** t_grid - (1 + r_gross - drag_spy) ** t_grid)
    diff_qqq = P * ((1 + r_gross - drag_qqq_new) ** t_grid - (1 + r_gross - drag_qqq_old) ** t_grid)

    # 左右时间区阴影带
    ax.axvspan(0, 1.5, color='#DCFCE7', alpha=0.72, zorder=1)
    ax.axvspan(10.0, 20.5, color='#EFF6FF', alpha=0.65, zorder=1)

    ax.plot(t_grid, diff_sp, color='#0F4C81', lw=3.0, zorder=4,
            label='标普 500 同源：老式 UIT（SPY）比开放式 RIC（VOO）多损金额')
    ax.plot(t_grid, diff_qqq, color='#0284C7', lw=2.4, linestyle='--', zorder=4,
            label='纳指 100 同源：QQQ 转制前（UIT）比转制后（RIC）多损金额')

    # 标出关键节点（45天、5年、10年、20年）
    milestones = [45 / 365, 5.0, 10.0, 20.0]
    m_sp = [P * ((1 + r_gross - drag_voo) ** t - (1 + r_gross - drag_spy) ** t) for t in milestones]
    m_qqq_20 = P * ((1 + r_gross - drag_qqq_new) ** 20 - (1 + r_gross - drag_qqq_old) ** 20)

    ax.scatter(milestones, m_sp, color='#0F4C81', s=58, zorder=6)
    ax.scatter([20.0], [m_qqq_20], color='#0284C7', s=52, zorder=6)

    # 节点标注（大字号、零遮挡）
    ax.annotate(f'45 天波段：仅差 {m_sp[0]:.1f} 美元\n（外壳差可忽略，盘口流动性优先）',
                xy=(45 / 365, m_sp[0]), xytext=(1.9, 3650),
                fontsize=10.6, fontweight='bold', color='#065F46',
                arrowprops=dict(arrowstyle='->', color='#059669', lw=1.8),
                bbox=dict(boxstyle='round,pad=0.38', fc='#ECFDF5', ec='#6EE7B7', lw=1.3))

    ax.text(5.0, m_sp[1] + 450, f'5 年\n{m_sp[1]:,.0f} 美元', ha='center', va='bottom',
            fontsize=10.4, fontweight='bold', color='#0F4C81')
    ax.text(10.0, m_sp[2] + 480, f'10 年\n{m_sp[2]:,.0f} 美元', ha='center', va='bottom',
            fontsize=10.6, fontweight='bold', color='#0F4C81')

    ax.annotate(f'20 年底仓：拉开至 {m_sp[3]:,.0f} 美元\n（复利放大磨损，开放式 RIC 优先）',
                xy=(20.0, m_sp[3]), xytext=(6.2, 6250),
                fontsize=10.6, fontweight='bold', color='#1E3A8A',
                arrowprops=dict(arrowstyle='->', color='#0F4C81', lw=1.8),
                bbox=dict(boxstyle='round,pad=0.38', fc='#EFF6FF', ec='#93C5FD', lw=1.3))

    ax.annotate(f'QQQ 2025-12 转制\n20 年省 {m_qqq_20:,.0f} 美元',
                xy=(20.0, m_qqq_20), xytext=(13.6, 380),
                fontsize=10.4, fontweight='bold', color='#0369A1',
                arrowprops=dict(arrowstyle='->', color='#0284C7', lw=1.6),
                bbox=dict(boxstyle='round,pad=0.34', fc='#F0F9FF', ec='#7DD3FC', lw=1.2))

    # 顶部区域标签
    ax.text(0.75, 10850, '波段/期权区', ha='center', va='top', fontsize=10.2, fontweight='bold', color='#047857')
    ax.text(15.2, 10850, '长期现货底仓区（复利显著放大外壳差）', ha='center', va='top', fontsize=10.4, fontweight='bold', color='#1D4ED8')

    ax.set_title('同指数外壳成本的时间剪刀差：老式 UIT vs. 现代开放式 RIC',
                 fontsize=14.4, fontweight='bold', color='#0F172A', pad=14)
    ax.set_xlabel('持有时长（年，左端起点为 45 天波段）', fontsize=11.6, color='#334155')
    ax.set_ylabel('每 10 万美元本金累计多损耗金额（美元）', fontsize=11.6, color='#334155')
    ax.set_xticks([0.123, 1, 5, 10, 15, 20])
    ax.set_xticklabels(['45天', '1年', '5年', '10年', '15年', '20年'], fontsize=11.2, color='#1E293B')
    ax.tick_params(axis='y', labelsize=11.0)
    ax.set_xlim(-0.3, 20.8)
    ax.set_ylim(-300, 11400)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.grid(True, linestyle='--', alpha=0.35, color='#94A3B8')
    ax.legend(loc='upper left', bbox_to_anchor=(0.08, 0.90), frameon=True,
              facecolor='#FFFFFF', edgecolor='#E2E8F0', fontsize=9.8)

    fig.text(0.5, 0.018, '模型口径：本金 10 万美元、年化基准总回报 10%、UIT 分红平均闲置 1.5 个月（标普股息率 1.3%，纳指转制前 0.6%）',
             ha='center', fontsize=9.5, color='#64748B')
    plt.tight_layout(rect=[0, 0.04, 1, 1])
    out = os.path.join(OUT_DIR, '01_shell_20y_compounding_drag.png')
    plt.savefig(out, dpi=300)
    plt.close()
    print('Saved:', out)


def make_fig4_uso_tax_cliff():
    """图 4：非美账户交易 USO（PTP）期权的交割悬崖"""
    fig, ax = plt.subplots(figsize=(9.2, 5.4), dpi=300)
    fig.patch.set_facecolor('#FFFFFF')
    ax.set_facecolor('#FFFFFF')

    categories = [
        '路径 A：到期前\n直接平仓期权\n（未交割份额）',
        '路径 B：行权卖出\n交易账面毛利\n（卖 100 股 @ 75）',
        '路径 B：1446(f)\n总卖出额 10% 预扣\n（7,500 × 10%）',
        '路径 B：税后\n最终实际损益\n（暴赚变倒亏）'
    ]
    vals = [400.0, 400.0, -750.0, -350.0]
    bar_colors = ['#059669', '#0284C7', '#DC2626', '#991B1B']

    x_pos = np.arange(len(categories))
    bars = ax.bar(x_pos, vals, width=0.50, color=bar_colors)
    ax.axhline(0, color='#0F172A', lw=1.4)

    for idx, (bar, v) in enumerate(zip(bars, vals)):
        if v >= 0:
            ax.text(bar.get_x() + bar.get_width() / 2, v + 32, f'+{v:,.0f} 美元',
                    ha='center', va='bottom', fontsize=12.2, fontweight='bold',
                    color='#065F46' if idx == 0 else '#0369A1')
        else:
            ax.text(bar.get_x() + bar.get_width() / 2, v - 36, f'{v:,.0f} 美元',
                    ha='center', va='top', fontsize=12.2, fontweight='bold', color='#991B1B')

    ax.annotate('致命暗礁：按【总卖出成交额】\n而非【净利润】强行预扣 10%！\nPTP 期权到期前必须纯平仓',
                xy=(2.0, -740), xytext=(0.05, -695),
                fontsize=11.0, fontweight='bold', color='#991B1B',
                arrowprops=dict(arrowstyle='->', color='#DC2626', lw=1.9),
                bbox=dict(boxstyle='round,pad=0.40', fc='#FEF2F2', ec='#FCA5A5', lw=1.3))

    ax.set_xticks(x_pos)
    ax.set_xticklabels(categories, fontsize=11.0, fontweight='bold', color='#1E293B')
    ax.set_ylabel('单张期权合约损益 / 预扣税额（美元）', fontsize=11.8, color='#334155')
    ax.tick_params(axis='y', labelsize=11.2)
    ax.set_ylim(-940, 580)
    ax.set_title('非美账户交易 PTP 合伙外壳期权：到期平仓 vs. 交割预扣税悬崖',
                 fontsize=14.1, fontweight='bold', color='#0F172A', pad=14)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.grid(True, axis='y', linestyle='--', alpha=0.35, color='#94A3B8')

    fig.text(0.5, 0.018, '算例演示：以 1 张原油期货合伙基金 USO 70 美元 Call（权利金 1 美元，到期涨至 75 美元）测算；未计佣金及合格通知豁免',
             ha='center', fontsize=9.5, color='#64748B')
    plt.tight_layout(rect=[0, 0.04, 1, 1])
    out = os.path.join(OUT_DIR, '01_uso_1446f_tax_cliff.png')
    plt.savefig(out, dpi=300)
    plt.close()
    print('Saved:', out)


def run_all_verifications():
    """复算第 01 讲全部核心算式，确保正文与图表零误差"""
    print('\n=== 1. AP 50,000 份标准篮子无套利走廊与溢价套利 ===')
    cu, nav = 50_000, 500.0
    notional = cu * nav
    c_basket_bps = 2.0
    fixed_fee = 1_500.0
    c_create_bps = fixed_fee / notional * 10_000
    half_bps = c_basket_bps + c_create_bps
    half_dollar = nav * half_bps / 10_000
    ap_net = (nav * 0.0010) * cu - notional * (c_basket_bps / 10_000) - fixed_fee
    print(f'单篮子名义值: {notional:,.0f} 美元 | 走廊半宽: ±{half_bps:.2f} bps (±{half_dollar:.2f} 美元/股) | +10bps 溢价净利: {ap_net:,.2f} 美元')

    print('\n=== 2. 同指数 UIT vs. 开放式 RIC 时间剪刀差核验（10 万美元，10% 年化基准） ===')
    P, r = 100_000.0, 0.10
    d_voo, d_spy = 0.0003, 0.000945 + 0.013 * 0.125 * r
    d_qn, d_qo = 0.0018, 0.0020 + 0.006 * 0.125 * r
    for name_t, t in [('45天', 45 / 365), ('1年', 1.0), ('5年', 5.0), ('10年', 10.0), ('20年', 20.0)]:
        sp_d = P * ((1 + r - d_voo) ** t - (1 + r - d_spy) ** t)
        qq_d = P * ((1 + r - d_qn) ** t - (1 + r - d_qo) ** t)
        print(f'{name_t:4s} | SPY比VOO多损: {sp_d:8,.2f} 美元 | QQQ转制省下: {qq_d:8,.2f} 美元')

    print('\n=== 3. USO (PTP) 1446(f) 交割预扣税算账 ===')
    gross = (75.0 - 70.0 - 1.0) * 100
    wh = 75.0 * 100 * 0.10
    print(f'平仓净利: +{gross:.2f} 美元 | 1446(f) 10% 预扣: -{wh:.2f} 美元 | 交割后实际损益: {gross - wh:.2f} 美元')


if __name__ == '__main__':
    make_fig1_ap_arbitrage()
    make_fig2_lqd_stress_band()
    make_fig3_shell_compounding_drag()
    make_fig4_uso_tax_cliff()
    run_all_verifications()
