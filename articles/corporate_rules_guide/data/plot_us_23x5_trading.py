import os
import io
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Wedge, Rectangle, Circle

# Set font for macOS
plt.rcParams['font.sans-serif'] = ['PingFang SC', 'Heiti SC', 'Arial Unicode MS', 'sans-serif']
plt.rcParams['axes.unicode_minus'] = False

out_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets')
os.makedirs(out_dir, exist_ok=True)


def draw_tray(ax, x, y, w, h, facecolor='#0e1525', edgecolor='#1e293b', lw=1.5, ls='-', zorder=1):
    tray = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.0,rounding_size=0.014",
        facecolor=facecolor, edgecolor=edgecolor, linewidth=lw, linestyle=ls, zorder=zorder
    )
    ax.add_patch(tray)


def draw_arrow(ax, x1, y1, x2, y2, color='#64748b', lw=2.0, rad=0.0, ls='-', zorder=5):
    arrow = FancyArrowPatch(
        (x1, y1), (x2, y2),
        arrowstyle='-|>', mutation_scale=13,
        color=color, linewidth=lw, linestyle=ls,
        connectionstyle=f"arc3,rad={rad}", zorder=zorder
    )
    ax.add_patch(arrow)


# ==============================================================================
# CHART 1: 美股 23/5 四层交易制度全景对照图（上：极简 24h 双时钟｜下：四层台阶矩阵）
# ==============================================================================
def create_chart_1():
    fig, ax = plt.subplots(figsize=(17.6, 12.2), dpi=300)
    fig.patch.set_facecolor('#0b0f17')
    ax.set_facecolor('#0b0f17')
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')

    # Main Title
    ax.text(0.5, 0.964, '美股交易时间“四层台阶”全景对照：2026 年 12 月 23/5 到底升级了什么？',
            ha='center', va='center', color='#f8fafc', fontsize=18.8, fontweight='bold')
    ax.text(0.5, 0.932, '本质一句话：将“民间夜盘”的底层基础设施拉齐至“盘前/盘后”的国家级标准，但交易护甲与期权生态仍非核心盘',
            ha='center', va='center', color='#94a3b8', fontsize=11.6)

    # ==========================================================================
    # TOP SECTION: Clean 24-Hour Dual-Timezone Ribbon [0.665 -> 0.900]
    # ==========================================================================
    draw_tray(ax, 0.024, 0.665, 0.952, 0.235, facecolor='#0e1525', edgecolor='#334155', lw=1.6)
    ax.text(0.044, 0.876, '上篇｜24 小时美东与北京双时钟切片（按 12 月美东冬令时：北京 ＝ 美东 ＋ 13h；夏令时 ＋ 12h）',
            ha='left', va='center', color='#e2e8f0', fontsize=12.4, fontweight='bold', zorder=3)

    x0 = 0.044
    total_w = 0.912
    unit = total_w / 24.0
    bar_y = 0.722
    bar_h = 0.102

    segments = [
        (0.0, 7.0, '#10262b', '#10b981', '#a7f3d0', '④ 官方新夜盘（7h）', '美东 21:00–04:00 ｜ 北京 10:00–17:00'),
        (7.0, 5.5, '#191d32', '#818cf8', '#e0e7ff', '② 传统盘前（5.5h）', '美东 04:00–09:30 ｜ 北京 17:00–22:30'),
        (12.5, 6.5, '#261e12', '#f59e0b', '#fef08a', '① 常规核心盘（6.5h）', '美东 09:30–16:00 ｜ 北京 22:30–05:00'),
        (19.0, 4.0, '#201930', '#a855f7', '#f3e8ff', '② 传统盘后（4h）', '美东 16:00–20:00\n北京 05:00–09:00'),
        (23.0, 1.0, '#2c141d', '#f43f5e', '#fda4af', '休市\n1h', '')
    ]

    for start_h, dur_h, bg, ec, tc, title, t_lbl in segments:
        sx = x0 + start_h * unit
        sw = dur_h * unit - 0.004
        box = FancyBboxPatch(
            (sx, bar_y), sw, bar_h,
            boxstyle="round,pad=0.0,rounding_size=0.008",
            facecolor=bg, edgecolor=ec, linewidth=2.0, zorder=3
        )
        ax.add_patch(box)
        if dur_h >= 2.0:
            is_multiline = '\n' in t_lbl
            ax.text(sx + sw / 2, bar_y + bar_h * (0.71 if is_multiline else 0.65), title, ha='center', va='center',
                    color=tc, fontsize=11.4, fontweight='bold', zorder=4)
            ax.text(sx + sw / 2, bar_y + bar_h * (0.28 if is_multiline else 0.27), t_lbl, ha='center', va='center',
                    color='#cbd5e1', fontsize=9.1, linespacing=1.26, zorder=4)
        else:
            ax.text(sx + sw / 2, bar_y + bar_h * 0.50, title, ha='center', va='center',
                    color=tc, fontsize=9.4, fontweight='bold', linespacing=1.18, zorder=4)

    ticks = [
        (0.0, '美东 21:00 / 北京 10:00', 'left'),
        (7.0, '04:00 / 17:00', 'center'),
        (12.5, '09:30 / 22:30', 'center'),
        (19.0, '16:00 / 05:00', 'center'),
        (24.0, '美东 20:00–21:00 / 北京 09:00–10:00', 'right')
    ]
    for h_val, t_str, ha_align in ticks:
        tx = x0 + h_val * unit
        ax.plot([tx, tx], [bar_y + bar_h + 0.003, bar_y + bar_h + 0.013], color='#64748b', lw=1.3, zorder=3)
        ax.text(tx, bar_y + bar_h + 0.025, t_str, ha=ha_align, va='center',
                color='#94a3b8', fontsize=9.0, zorder=4)

    # Bottom crisp annotation strip inside Top Tray
    ax.text(x0, 0.686, '★ 亚洲白天正常办公时段（冬令时 10:00–17:00）直连美股官方夜盘；美东 21:00–24:00 成交记次日交易日',
            ha='left', va='center', color='#34d399', fontsize=9.8, fontweight='bold', zorder=4)
    pause_x = x0 + 23.5 * unit
    draw_arrow(ax, pause_x, bar_y - 0.003, pause_x, 0.703, color='#f43f5e', lw=1.8)
    ax.text(0.956, 0.684, '1h 每日停机窗口：T+1 封账切日 ＋ 除权拆股刷新',
            ha='right', va='center', color='#fda4af', fontsize=9.3, fontweight='bold',
            bbox=dict(boxstyle='round,pad=0.22', facecolor='#2b141d', edgecolor='#f43f5e', lw=1.1), zorder=5)

    # ==========================================================================
    # BOTTOM SECTION: 4-Tier Comparison Matrix [0.048 -> 0.635]
    # ==========================================================================
    draw_tray(ax, 0.024, 0.048, 0.952, 0.587, facecolor='#0e1525', edgecolor='#334155', lw=1.6)
    ax.text(0.044, 0.608, '下篇｜四层交易制度底层对照矩阵',
            ha='left', va='center', color='#e2e8f0', fontsize=12.6, fontweight='bold', zorder=3)

    # Ultra-clean 3-Color Status Legend on top-right of Bottom Tray
    legend_items = [
        (0.425, '#102236', '#38bdf8', '#7dd3fc', '● 官方标准（★ 为 2026 新增接入）'),
        (0.678, '#261a16', '#e88d67', '#f5b89e', '◆ 替代 / 降级方案'),
        (0.835, '#151c29', '#64748b', '#94a3b8', '○ 未启用 / 暂无')
    ]
    for lx, lbg, lec, ltc, ltxt in legend_items:
        ax.text(lx, 0.608, ltxt, ha='left', va='center', color=ltc, fontsize=9.3, fontweight='bold',
                bbox=dict(boxstyle='round,pad=0.23', facecolor=lbg, edgecolor=lec, lw=1.15), zorder=4)

    # Column layout: [Left Group Strip] [Row Label] [Col1 Core] [Col2 Pre/Post] [Col3 Old ATS] [Col4 New 23/5]
    x_grp = 0.036
    w_grp = 0.032
    x_lbl = 0.074
    w_lbl = 0.144
    col_xs = [0.224, 0.409, 0.594, 0.779]
    col_w = 0.178

    # Column Header Cards (Col 3 uses calm historical slate instead of alarm red)
    hdr_y = 0.525
    hdr_h = 0.058
    headers = [
        (col_xs[0], '#261e12', '#f59e0b', '#fef08a', '① 常规核心盘 (Core)', '09:30–16:00 ET｜满配主场'),
        (col_xs[1], '#191d32', '#818cf8', '#e0e7ff', '② 传统盘前 / 盘后', '04:00–09:30 & 16:00–20:00 ET'),
        (col_xs[2], '#18202f', '#64748b', '#cbd5e1', '③ 旧民间夜盘（2026.12前）', '20:00–04:00 ET｜历史参照'),
        (col_xs[3], '#102822', '#10b981', '#a7f3d0', '④ 2026.12 官方新夜盘', '21:00–04:00 ET｜基建拉齐')
    ]
    for cx, bg, ec, tc, t1, t2 in headers:
        hb = FancyBboxPatch((cx, hdr_y), col_w, hdr_h, boxstyle="round,pad=0.0,rounding_size=0.008",
                            facecolor=bg, edgecolor=ec, linewidth=1.8, zorder=3)
        ax.add_patch(hb)
        ax.text(cx + col_w / 2, hdr_y + hdr_h * 0.65, t1, ha='center', va='center',
                color=tc, fontsize=11.0, fontweight='bold', zorder=4)
        ax.text(cx + col_w / 2, hdr_y + hdr_h * 0.25, t2, ha='center', va='center',
                color='#cbd5e1', fontsize=8.8, zorder=4)

    # Row Label Header
    lh = FancyBboxPatch((x_lbl, hdr_y), w_lbl, hdr_h, boxstyle="round,pad=0.0,rounding_size=0.008",
                        facecolor='#151d2e', edgecolor='#334155', linewidth=1.3, zorder=3)
    ax.add_patch(lh)
    ax.text(x_lbl + w_lbl / 2, hdr_y + hdr_h / 2, '制度对照维度', ha='center', va='center',
            color='#cbd5e1', fontsize=10.8, fontweight='bold', zorder=4)

    # 6 Rows: Top 3 = Infrastructure, Bottom 3 = Protections & Ecosystem
    row_h = 0.068
    row_ys = [0.448, 0.373, 0.298, 0.214, 0.139, 0.064]

    # Left vertical group badges — NEUTRAL slate-blue
    grp1 = FancyBboxPatch((x_grp, row_ys[2]), w_grp, (row_ys[0] + row_h) - row_ys[2],
                          boxstyle="round,pad=0.0,rounding_size=0.006",
                          facecolor='#162033', edgecolor='#64748b', linewidth=1.5, zorder=3)
    ax.add_patch(grp1)
    ax.text(x_grp + w_grp / 2, (row_ys[0] + row_h + row_ys[2]) / 2, '底\n层\n基\n建',
            ha='center', va='center', color='#cbd5e1', fontsize=10.6, fontweight='bold', linespacing=1.45, zorder=4)

    grp2 = FancyBboxPatch((x_grp, row_ys[5]), w_grp, (row_ys[3] + row_h) - row_ys[5],
                          boxstyle="round,pad=0.0,rounding_size=0.006",
                          facecolor='#162033', edgecolor='#64748b', linewidth=1.5, zorder=3)
    ax.add_patch(grp2)
    ax.text(x_grp + w_grp / 2, (row_ys[3] + row_h + row_ys[5]) / 2, '保\n护\n与\n生\n态',
            ha='center', va='center', color='#cbd5e1', fontsize=10.6, fontweight='bold', linespacing=1.32, zorder=4)

    # Horizontal divider line separating Group 1 and Group 2
    div_y = (row_ys[2] + row_ys[3] + row_h) / 2
    ax.plot([x_grp, 0.958], [div_y, div_y], color='#475569', lw=1.2, ls='--', zorder=2)

    # Ultra-clean 3-Color Status Dictionary (NO red, NO amber collision with Core Gold, NO extra green):
    # 'std'     = Cool Blue (官方标准，含 2026 新增 ★)
    # 'std_new' = Same Cool Blue with subtle crisp emphasis border for 2026 ★
    # 'alt'     = Warm Terracotta / Coral (替代 / 降级方案：能运转但非官方完整标准)
    # 'off'     = Calm Muted Slate (未启用 / 暂无：非核心盘常态)
    STYLES = {
        'std':     ('#102033', '#38bdf8', '#bae6fd', '#cbd5e1', 1.25),
        'std_new': ('#11273d', '#38bdf8', '#e0f2fe', '#bae6fd', 2.05),
        'alt':     ('#251915', '#e88d67', '#f5b89e', '#d6ccc2', 1.35),
        'off':     ('#141b27', '#475569', '#b8c4d6', '#8b9bb4', 1.15),
    }

    rows_data = [
        ('1. 撮合场馆', [
            ('std',     '● 全部持牌国家级交易所\n纽交所主板 / 纳斯达克 / Arca 等'),
            ('std',     '● 主流持牌国家级交易所\n纳斯达克 / Arca / EDGX / MEMX 等'),
            ('alt',     '◆ 场外私有平台 (ATS)\nBlue Ocean 等（可交易，非持牌所）'),
            ('std_new', '★ 五大持牌国家级交易所\n纳斯达克 / Arca / EDGX / MEMX / 24X')
        ]),
        ('2. 全美合并行情\n（官方 SIP）', [
            ('std',     '● CTA / UTP 官方合并行情\n实时播报全美最优买卖价 NBBO'),
            ('std',     '● CTA / UTP 官方合并行情\n原覆盖美东 04:00–20:00'),
            ('alt',     '◆ 各 ATS 私有报价源\n无全美统一官方合并行情'),
            ('std_new', '★ CTA / UTP 官方合并行情\n2026.12.6 起首次延至 23/5')
        ]),
        ('3. 中央清算担保\n（DTCC / NSCC）', [
            ('std',     '● NSCC 实时中央对手方担保\n成交即时纳入 T+1 清算'),
            ('std',     '● NSCC 当日窗口清算担保\n正常纳入 T+1 清算流水'),
            ('alt',     '◆ 延迟至次晨补清\n隔夜无实时担保，极端行情易撤单'),
            ('std_new', '★ NSCC 24x5 实时担保\n2026.6.28 起全天候实时兜底')
        ]),
        ('4. 日间三大护甲\n（市价/611/LULD）', [
            ('std',     '● 三项全部启用\n市价单 ＋ Rule 611 ＋ LULD'),
            ('off',     '○ 三项均不启用\n仅限限价单，无 611 与 LULD'),
            ('off',     '○ 三项均不启用\n仅限限价单，无官方统一保护'),
            ('off',     '○ 三项均不启用\nSIP 可见报价，但不强制扫低价')
        ]),
        ('5. 价格波动护栏', [
            ('std',     '● LULD 动态涨跌幅熔断\n5 分钟停牌 ＋ 集合竞价重启'),
            ('off',     '○ 无官方统一涨跌熔断\n主要依赖各券商防错价限幅'),
            ('off',     '○ 无全市场统一护栏\n由各 ATS 平台自定义风控'),
            ('alt',     '◆ ±20% 静态价格护栏\n超限直接拒单（静态替代 LULD）')
        ]),
        ('6. 期权与主力生态', [
            ('std',     '● 个股期权同步 ＋ 机构主力\n公募 / 养老金 / 主做市商深盘'),
            ('off',     '○ 无标准个股期权\n以盘前 / 盘后财报事件流为主'),
            ('off',     '○ 无标准个股期权\n以亚太散户交易为主，盘口较薄'),
            ('off',     '○ 无标准个股期权\n美国公募近 0%，散户直面做市商')
        ])
    ]

    for r_idx, (r_label, cells) in enumerate(rows_data):
        ry = row_ys[r_idx]
        rl = FancyBboxPatch((x_lbl, ry), w_lbl, row_h, boxstyle="round,pad=0.0,rounding_size=0.007",
                            facecolor='#141c2c', edgecolor='#334155', linewidth=1.2, zorder=3)
        ax.add_patch(rl)
        ax.text(x_lbl + w_lbl / 2, ry + row_h / 2, r_label, ha='center', va='center',
                color='#e2e8f0', fontsize=10.3, fontweight='bold', linespacing=1.32, zorder=4)

        for c_idx, (st, txt) in enumerate(cells):
            bg, ec, tc, sub_c, lw_cell = STYLES[st]
            cb = FancyBboxPatch((col_xs[c_idx], ry), col_w, row_h,
                                boxstyle="round,pad=0.0,rounding_size=0.007",
                                facecolor=bg, edgecolor=ec, linewidth=lw_cell, zorder=3)
            ax.add_patch(cb)
            lines = txt.split('\n')
            ax.text(col_xs[c_idx] + col_w / 2, ry + row_h * 0.67, lines[0],
                    ha='center', va='center', color=tc, fontsize=9.8, fontweight='bold', zorder=4)
            ax.text(col_xs[c_idx] + col_w / 2, ry + row_h * 0.27, lines[1],
                    ha='center', va='center', color=sub_c, fontsize=8.6, zorder=4)

    # Footer
    ax.text(0.5, 0.018, '注：依据 SEC 批复文件（含 CTA/UTP 23/5 修订案 34-105779/105780）、DTCC/NSCC 2026 年 6 月公报及 Nasdaq / NYSE Arca 规则整理。',
            ha='center', va='center', color='#64748b', fontsize=9.0)

    out_path = os.path.join(out_dir, 'special_us_23x5_four_tiers_and_clock.png')
    plt.savefig(out_path, dpi=300, facecolor=fig.get_facecolor(), edgecolor='none', bbox_inches='tight', pad_inches=0.22)
    plt.close(fig)
    print(f"Saved Chart 1 to: {out_path}")


# ==============================================================================
# CHART 2: 白天核心盘 vs 深夜官方盘：四大底层市场生态解剖图（2x2 零复读微结构图）
# ==============================================================================
def create_chart_2():
    fig, ax = plt.subplots(figsize=(17.2, 11.2), dpi=300)
    fig.patch.set_facecolor('#0b0f17')
    ax.set_facecolor('#0b0f17')
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')

    # Main Title
    ax.text(0.5, 0.962, '基建拉齐了，为何夜盘依然不是核心盘？——四大底层市场生态解剖',
            ha='center', va='center', color='#f8fafc', fontsize=18.6, fontweight='bold')
    ax.text(0.5, 0.927, '剥开表面规则，看懂深夜盘口的真实对手盘、ETF 套利断链、期权锁笼与华尔街内部博弈',
            ha='center', va='center', color='#94a3b8', fontsize=11.6)

    cards = [
        # (x, y, accent, title, tag1, bg1, ec1, tc1, body1, tag2, bg2, ec2, tc2, body2)
        (0.025, 0.490, '#38bdf8', '① 成交厚度与对手盘突变',
         '白天核心盘（09:30–16:00 ET）', '#12202c', '#38bdf8', '#7dd3fc',
         '• 承载全美绝大部分日均成交，订单簿深度极厚、买卖点差极窄\n'
         '• 机构主力全面在场：公募基金、养老金、对冲基金与主做市商充分博弈',
         '深夜官方盘（21:00–04:00 ET）', '#24161e', '#fb7185', '#fda4af',
         '• 历史仅占日均总量约 0.2% ~ 不足 1%，高度集中于少数头部科技股\n'
         '• 75% ~ 80% 来自亚太散户（韩国占亚洲峰值逾 75%），美国公募参与近 0%\n'
         '• 对手盘主要为电子做市商（Citadel Securities 等），点差常宽至正盘约 3 倍'),

        (0.515, 0.490, '#f59e0b', '② ETF 净值锚定与套利链条',
         '白天核心盘：套利绳索紧绷', '#231e13', '#f59e0b', '#fde68a',
         '• 底层一篮子美股同步交易，授权参与商（AP）可实时申购 / 赎回 ETF 份额\n'
         '• 市价一旦偏离净值（NAV），套利盘秒级进场抹平价差，紧锁公允价值',
         '深夜官方盘：一级申赎通道停摆', '#24161e', '#f43f5e', '#fda4af',
         '• 底层现货主市场闭市，AP 无法高效获取一篮子股票完成一级申赎对冲\n'
         '• 做市商承担无对冲隔夜存货风险，被迫拉宽报价甚至暂时撤单\n'
         '• 夜盘 ETF 脱离净值引力，极易出现大幅折溢价与“乌龙指”剧烈失真'),

        (0.025, 0.055, '#a855f7', '③ 正股与个股期权的时间断层',
         '白天核心盘：现货与衍生品同频共振', '#1d182d', '#a855f7', '#e9d5ff',
         '• 正股与 OCC 清算的标准个股期权在美东 9:30–16:00 同步连续成交\n'
         '• 机构与重仓投资者可随时通过卖认购、买认沽或移仓平仓动态对冲',
         '深夜官方盘：正股单飞，期权锁笼', '#24161e', '#fb7185', '#fda4af',
         '• 正股已进入 23/5 连续定价，但 OCC 标准个股期权尚未纳入 23/5 夜盘\n'
         '• 若亚洲白天突发地缘或央行黑天鹅，正股夜盘暴跌而期权无法平仓调整\n'
         '• 重仓期权组合（如 Sell Put）将在美东 9:30 开盘瞬间直面跳空＋隐波夹击'),

        (0.515, 0.055, '#10b981', '④ 华尔街内部的两派利益博弈',
         '扩张推进派：交易所 ＋ 互联网券商', '#102620', '#10b981', '#a7f3d0',
         '• 纳斯达克、NYSE Arca 与零售券商直面 24/7 加密与期货竞争，急需留住\n'
         '  迅速膨胀的日韩等亚太日间散户订单，夺回过去流向场外 ATS 的成交量',
         '审慎约束派：SIFMA / ICI / 晨星等机构', '#1d1f2d', '#818cf8', '#c7d2fe',
         '• 警告散户在薄盘口与夜盘 ETF 中易被高点差收割“隐形流动性税”\n'
         '• 担忧 24 小时后台风控与清算压力——最终双方博弈折中出\n'
         '  “晚 8 点统一截止 ＋ 1 小时强制停机 ＋ ±20% 静态护栏”的现行 23/5 框架')
    ]

    card_w = 0.460
    card_h = 0.405

    for cx, cy, acc, title, tag1, bg1, ec1, tc1, body1, tag2, bg2, ec2, tc2, body2 in cards:
        # Outer Card
        outer = FancyBboxPatch((cx, cy), card_w, card_h, boxstyle="round,pad=0.0,rounding_size=0.015",
                               facecolor='#111827', edgecolor=acc, linewidth=1.9, zorder=2)
        ax.add_patch(outer)

        # Card Header Bar
        ax.text(cx + 0.020, cy + card_h - 0.032, title, ha='left', va='center',
                color=acc, fontsize=13.8, fontweight='bold', zorder=3)
        ax.plot([cx + 0.016, cx + card_w - 0.016], [cy + card_h - 0.058, cy + card_h - 0.058],
                color='#1e293b', lw=1.2, zorder=3)

        # Top Sub-Box (Core / Pro-Expansion)
        s1_y = cy + 0.214
        s1_h = 0.122
        sub1 = FancyBboxPatch((cx + 0.016, s1_y), card_w - 0.032, s1_h,
                              boxstyle="round,pad=0.0,rounding_size=0.010",
                              facecolor=bg1, edgecolor=ec1, linewidth=1.3, zorder=3)
        ax.add_patch(sub1)
        ax.text(cx + 0.028, s1_y + s1_h - 0.024, tag1, ha='left', va='center',
                color=tc1, fontsize=11.6, fontweight='bold', zorder=4)
        ax.text(cx + 0.028, s1_y + 0.044, body1, ha='left', va='center',
                color='#e2e8f0', fontsize=11.0, linespacing=1.68, zorder=4)

        # Bottom Sub-Box (Overnight / Skeptics)
        s2_y = cy + 0.016
        s2_h = 0.180
        sub2 = FancyBboxPatch((cx + 0.016, s2_y), card_w - 0.032, s2_h,
                              boxstyle="round,pad=0.0,rounding_size=0.010",
                              facecolor=bg2, edgecolor=ec2, linewidth=1.3, zorder=3)
        ax.add_patch(sub2)
        ax.text(cx + 0.028, s2_y + s2_h - 0.026, tag2, ha='left', va='center',
                color=tc2, fontsize=11.6, fontweight='bold', zorder=4)
        ax.text(cx + 0.028, s2_y + 0.072, body2, ha='left', va='center',
                color='#e2e8f0', fontsize=11.0, linespacing=1.68, zorder=4)

    # Footer
    ax.text(0.5, 0.018, '注：隔夜成交占比、亚太散户份额、做市商点差倍数与 ETF AP 套利及行业讨论综合自 SEC、Nasdaq、Morningstar、SIFMA 与 ICI 公开研究及报告。',
            ha='center', va='center', color='#64748b', fontsize=9.0)

    out_path = os.path.join(out_dir, 'special_us_23x5_ecosystem_contrast.png')
    plt.savefig(out_path, dpi=300, facecolor=fig.get_facecolor(), edgecolor='none', bbox_inches='tight', pad_inches=0.22)
    plt.close(fig)
    print(f"Saved Chart 2 to: {out_path}")


def create_cover():
    # Exact 2.35:1 ultra-wide cover (1410 x 600 px) — strictly zero text, zero logos, zero numerals
    fig = plt.figure(figsize=(14.1, 6.0), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(-2.35, 2.35)
    ax.set_ylim(-1.0, 1.0)
    ax.set_aspect('equal')
    ax.axis('off')

    ny, nx = 300, 400
    y_grid = np.linspace(-1.0, 1.0, ny)[:, None]
    x_grid = np.linspace(-2.35, 2.35, nx)[None, :]
    horizon_y = -0.34

    rgb = np.zeros((ny, nx, 3), dtype=float)
    sky_mask = y_grid >= horizon_y
    sky_t = np.clip((y_grid - horizon_y) / (1.0 - horizon_y), 0, 1)
    radial = np.exp(-(x_grid ** 2) / 2.2) * np.exp(-((y_grid - 0.05) ** 2) / 0.55)
    rgb[:, :, 0] = np.where(sky_mask, 0.025 + 0.035 * (1 - sky_t) + 0.03 * radial, 0.020 + 0.025 * radial)
    rgb[:, :, 1] = np.where(sky_mask, 0.040 + 0.065 * (1 - sky_t) + 0.05 * radial, 0.032 + 0.045 * radial)
    rgb[:, :, 2] = np.where(sky_mask, 0.075 + 0.115 * (1 - sky_t) + 0.09 * radial, 0.060 + 0.080 * radial)

    ax.imshow(rgb, extent=[-2.35, 2.35, -1.0, 1.0], origin='lower', aspect='auto', zorder=0)

    x_line = np.linspace(-2.35, 2.35, 400)
    ax.plot(x_line, np.full_like(x_line, horizon_y), color='#38bdf8', alpha=0.22, lw=1.2, zorder=1)
    ax.plot(x_line, np.full_like(x_line, horizon_y), color='#94a3b8', alpha=0.14, lw=0.6, zorder=1)

    buildings_left = [
        (-2.32, 0.16, 0.62), (-2.14, 0.13, 0.44), (-1.99, 0.18, 0.78),
        (-1.79, 0.14, 0.52), (-1.63, 0.12, 0.36), (-1.49, 0.15, 0.58), (-1.32, 0.11, 0.28)
    ]
    buildings_right = [
        (1.22, 0.12, 0.30), (1.36, 0.15, 0.54), (1.53, 0.13, 0.40),
        (1.68, 0.18, 0.82), (1.88, 0.14, 0.48), (2.04, 0.16, 0.66), (2.22, 0.13, 0.38)
    ]
    for bx, bw, bh in buildings_left + buildings_right:
        b = Rectangle((bx, horizon_y), bw, bh, facecolor='#080d18', edgecolor='#1e293b', linewidth=0.7, alpha=0.95, zorder=2)
        ax.add_patch(b)
        refl = Rectangle((bx, horizon_y - bh * 0.58), bw, bh * 0.58, facecolor='#070c16', edgecolor='none', alpha=0.55, zorder=2)
        ax.add_patch(refl)

    xs = np.linspace(-2.35, 2.35, 700)
    cy = 0.04
    envelope = np.exp(-(xs ** 2) / 3.8)
    for phase, freq, amp, col, alp, lw in [
        (0.0, 2.3, 0.16, '#38bdf8', 0.16, 4.5),
        (0.0, 2.3, 0.16, '#38bdf8', 0.45, 1.4),
        (1.1, 1.9, 0.12, '#fbbf24', 0.16, 4.0),
        (1.1, 1.9, 0.12, '#fbbf24', 0.42, 1.3),
        (2.4, 2.8, 0.08, '#67e8f9', 0.25, 0.9),
    ]:
        ys = cy + amp * np.sin(freq * xs + phase) * (0.45 + 0.55 * envelope)
        ax.plot(xs, ys, color=col, alpha=alp, linewidth=lw, zorder=3)

    for r_ring, lw_r, alp_r, col_r in [(0.74, 0.8, 0.18, '#38bdf8'), (0.43, 0.8, 0.22, '#fbbf24'), (0.37, 0.6, 0.14, '#67e8f9')]:
        c = Circle((0, cy), r_ring, fill=False, edgecolor=col_r, linewidth=lw_r, alpha=alp_r, zorder=3)
        ax.add_patch(c)

    r_outer = 0.64
    width_ring = 0.145
    gap_deg = 2.6

    for h in range(24):
        theta2 = 90.0 - h * 15.0 - gap_deg / 2.0
        theta1 = 90.0 - (h + 1) * 15.0 + gap_deg / 2.0

        if h == 23:
            w_pause = Wedge((0, cy), r_outer, theta1, theta2, width=width_ring,
                            facecolor='#090d16', edgecolor='#f43f5e', linewidth=1.1, alpha=0.92, zorder=5)
            ax.add_patch(w_pause)
        else:
            is_core = 12 <= h <= 18
            base_col = '#fbbf24' if is_core else '#38bdf8'
            face_col = '#92610c' if is_core else '#0c3b5e'
            w_bloom = Wedge((0, cy), r_outer + 0.025, theta1 - 0.5, theta2 + 0.5, width=width_ring + 0.05,
                            facecolor=base_col, edgecolor='none', alpha=0.11, zorder=4)
            ax.add_patch(w_bloom)
            w_seg = Wedge((0, cy), r_outer, theta1, theta2, width=width_ring,
                          facecolor=face_col, edgecolor=base_col, linewidth=1.4, alpha=0.92, zorder=5)
            ax.add_patch(w_seg)
            w_rim = Wedge((0, cy), r_outer - 0.015, theta1 + 0.6, theta2 - 0.6, width=0.018,
                          facecolor=base_col, edgecolor='none', alpha=0.75, zorder=6)
            ax.add_patch(w_rim)

    for k, (rw, ry, alp) in enumerate([(0.95, -0.52, 0.08), (0.68, -0.62, 0.06), (0.45, -0.74, 0.04)]):
        ax.plot([-rw, rw], [ry, ry], color='#38bdf8' if k % 2 == 0 else '#fbbf24', lw=1.4, alpha=alp, zorder=2)

    out_path = os.path.join(out_dir, 'cover_special_23x5_2.35x1.jpg')
    buf = io.BytesIO()
    fig.savefig(buf, format='png', dpi=100, facecolor='#060a12')
    plt.close(fig)
    buf.seek(0)
    im = Image.open(buf).convert('RGB')
    im.save(out_path, format='JPEG', quality=93)
    print(f"Saved Cover to: {out_path} ({im.size})")


if __name__ == "__main__":
    create_cover()
    create_chart_1()
    create_chart_2()
