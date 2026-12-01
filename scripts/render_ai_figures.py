"""Programmatically render all 27 original, publication-grade vector SVG figures
for AI-Architecture-Notes.

Uses pure Python math + clean SVG primitives for deterministic, dependency-free,
offline-ready crisp typography, architectural blueprints, and quantitative math plots.
"""
from __future__ import annotations
from html import escape
import math
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs/assets/images/textbook"
OUT.mkdir(parents=True, exist_ok=True)

FONT = "system-ui,-apple-system,'Microsoft YaHei','Noto Sans SC',sans-serif"
MONO = "'JetBrains Mono','Consolas',monospace"


class Canvas:
    def __init__(self, width: int, height: int, title: str, subtitle: str = ""):
        self.w = width
        self.h = height
        self.lines: list[str] = [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-label="{escape(title)}">',
            "<defs>",
            '<marker id="arrN" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,1 L7,4 L0,7 Z" fill="#1a2b4c"/></marker>',
            '<marker id="arrB" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,1 L7,4 L0,7 Z" fill="#26538d"/></marker>',
            '<marker id="arrG" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,1 L7,4 L0,7 Z" fill="#1e6f50"/></marker>',
            '<marker id="arrO" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,1 L7,4 L0,7 Z" fill="#c25915"/></marker>',
            '<marker id="arrP" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,1 L7,4 L0,7 Z" fill="#6a2c91"/></marker>',
            '<marker id="arrR" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,1 L7,4 L0,7 Z" fill="#a82e2e"/></marker>',
            '<marker id="inhR" markerWidth="8" markerHeight="10" refX="4" refY="5" orient="auto"><line x1="4" y1="1" x2="4" y2="9" stroke="#a82e2e" stroke-width="2.4"/></marker>',
            "</defs>",
            f'<rect x="0" y="0" width="{width}" height="{height}" rx="12" fill="#ffffff" stroke="#ccd6e4" stroke-width="1.5"/>',
            f'<rect x="0" y="0" width="{width}" height="46" rx="12" fill="#1a2b4c"/>',
            f'<rect x="0" y="24" width="{width}" height="22" fill="#1a2b4c"/>',
            f'<text x="24" y="29" font-family="{FONT}" font-size="15" font-weight="700" fill="#ffffff">{escape(title)}</text>',
        ]
        if subtitle:
            self.lines.append(
                f'<text x="{width - 22}" y="29" text-anchor="end" font-family="{FONT}" font-size="11.5" fill="#d0ddf0">{escape(subtitle)}</text>'
            )

    def zone(self, x: float, y: float, w: float, h: float, label: str = "", fill: str = "#f5f7fb", stroke: str = "#cbd6e6", dash: str = "", rx: int = 8, label_color: str = "#1a2b4c"):
        d_attr = f' stroke-dasharray="{dash}"' if dash else ""
        self.lines.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="1.3"{d_attr}/>')
        if label:
            self.lines.append(f'<text x="{x + 14}" y="{y + 21}" font-family="{FONT}" font-size="12" font-weight="700" fill="{label_color}">{escape(label)}</text>')

    def card(self, x: float, y: float, w: float, h: float, title: str, subs: list[str] | None = None, fill: str = "#ecf1f8", stroke: str = "#26538d", title_color: str = "#14223d", sub_color: str = "#36465e", rx: int = 8, mono_sub: bool = False):
        self.lines.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="1.4"/>')
        subs = subs or []
        start_y = y + 21 if subs else y + h / 2 + 4.5
        self.lines.append(f'<text x="{x + w / 2}" y="{start_y:.1f}" text-anchor="middle" font-family="{FONT}" font-size="11.8" font-weight="700" fill="{title_color}">{escape(title)}</text>')
        fam = MONO if mono_sub else FONT
        for i, line in enumerate(subs):
            self.lines.append(f'<text x="{x + w / 2}" y="{start_y + 16.5 + i * 15:.1f}" text-anchor="middle" font-family="{fam}" font-size="10.3" fill="{sub_color}">{escape(line)}</text>')

    def pill(self, cx: float, cy: float, w: float, h: float, text: str, fill: str = "#26538d", color: str = "#ffffff", stroke: str = "none", size: float = 10.8):
        s_attr = f' stroke="{stroke}" stroke-width="1.2"' if stroke != "none" else ""
        self.lines.append(f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" rx="{h / 2}" fill="{fill}"{s_attr}/>')
        self.lines.append(f'<text x="{cx}" y="{cy + 3.8}" text-anchor="middle" font-family="{FONT}" font-size="{size}" font-weight="700" fill="{color}">{escape(text)}</text>')

    def text(self, x: float, y: float, s: str, size: float = 11.2, color: str = "#1e2530", anchor: str = "start", weight: str = "400", mono: bool = False):
        fam = MONO if mono else FONT
        self.lines.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{fam}" font-size="{size}" font-weight="{weight}" fill="{color}">{escape(s)}</text>')

    def line(self, x1: float, y1: float, x2: float, y2: float, color: str = "#93a5be", width: float = 1.2, dash: str = ""):
        d_attr = f' stroke-dasharray="{dash}"' if dash else ""
        self.lines.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{width}"{d_attr}/>')

    def arrow(self, d: str, color: str = "#26538d", marker: str = "arrB", width: float = 2.0, dash: str = ""):
        d_attr = f' stroke-dasharray="{dash}"' if dash else ""
        m_attr = f' marker-end="url(#{marker})"' if marker else ""
        self.lines.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{d_attr}{m_attr}/>')

    def polyline(self, pts: list[tuple[float, float]], color: str = "#26538d", width: float = 2.4, dash: str = "", fill: str = "none", opacity: float = 1.0):
        coord = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        d_attr = f' stroke-dasharray="{dash}"' if dash else ""
        o_attr = f' opacity="{opacity}"' if opacity < 1.0 else ""
        self.lines.append(f'<polyline points="{coord}" fill="{fill}" stroke="{color}" stroke-width="{width}"{d_attr}{o_attr}/>')

    def polygon(self, pts: list[tuple[float, float]], fill: str = "#dce7f7", stroke: str = "none", opacity: float = 1.0):
        coord = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        s_attr = f' stroke="{stroke}" stroke-width="1.2"' if stroke != "none" else ""
        self.lines.append(f'<polygon points="{coord}" fill="{fill}" opacity="{opacity}"{s_attr}/>')

    def circle(self, cx: float, cy: float, r: float, fill: str = "#dce7f7", stroke: str = "#26538d", label: str = "", label_color: str = "#14223d", size: float = 10.5):
        self.lines.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1.4"/>')
        if label:
            self.lines.append(f'<text x="{cx:.1f}" y="{cy + 3.8:.1f}" text-anchor="middle" font-family="{FONT}" font-size="{size}" font-weight="700" fill="{label_color}">{escape(label)}</text>')

    def rect(self, x: float, y: float, w: float, h: float, fill: str = "#ecf1f8", stroke: str = "#26538d", rx: int = 4, opacity: float = 1.0):
        s_attr = f' stroke="{stroke}" stroke-width="1.1"' if stroke != "none" else ""
        o_attr = f' opacity="{opacity}"' if opacity < 1.0 else ""
        self.lines.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}"{s_attr}{o_attr}/>')

    def axes(self, ox: float, oy: float, w: float, h: float, xlabel: str, ylabel: str):
        self.arrow(f"M{ox} {oy} H{ox + w}", "#1a2b4c", "arrN", 1.6)
        self.arrow(f"M{ox} {oy} V{oy - h}", "#1a2b4c", "arrN", 1.6)
        self.text(ox + w / 2, oy + 22, xlabel, 10.8, "#1a2b4c", "middle", "700")
        self.lines.append(
            f'<text x="{ox - 28}" y="{oy - h / 2}" text-anchor="middle" transform="rotate(-90 {ox - 28} {oy - h / 2})" font-family="{FONT}" font-size="10.8" font-weight="700" fill="#1a2b4c">{escape(ylabel)}</text>'
        )

    def footer(self, note: str):
        self.lines.append(f'<text x="{self.w / 2}" y="{self.h - 12}" text-anchor="middle" font-family="{FONT}" font-size="10.3" fill="#546378">{escape(note)}</text>')

    def save(self, filename: str):
        self.lines.append("</svg>")
        svg_str = "\n".join(self.lines) + "\n"
        ET.fromstring(svg_str)
        (OUT / filename).write_text(svg_str, encoding="utf-8")


def render_overview():
    c = Canvas(1040, 565, "现代AI架构原理八维知识体系：数理先验、归纳偏置演化与科学基础模型", "Ch00–Ch23 + Toolkit")
    c.zone(18, 58, 1004, 224, "上半层：数理统计先验底座与四大基础几何架构簇（Ch00–Ch16）", "#f4f7fc", "#c2d1e5")
    top_cards = [
        (34, 92, 186, 86, "第一篇 数理与贝叶斯底座", ["Ch00 矩阵分解与自动微分", "Ch01 贝叶斯后验预测分布", "Ch02–03 AdamW/GP/SCM先验"], "#e8effa", "#26538d"),
        (234, 92, 182, 86, "第二篇 经典与梯度提升树", ["Ch04 高维Lasso/核SVM", "Ch05 XGBoost二阶泰勒分裂", "LightGBM/CatBoost表格基线"], "#e8f5ee", "#1e6f50"),
        (430, 92, 186, 86, "第三篇 深度模块与卷积流", ["Ch06 数值嵌入/RMSNorm/残差", "Ch07 空洞卷积与基序扫描", "平移等变性与感受野扩张"], "#fef3e6", "#c25915"),
        (630, 92, 186, 86, "第四篇 门控序列与动力学", ["Ch08–09 BPTT/LSTM/BiLSTM", "Ch10 结构化状态空间Mamba", "Ch11 BINGO GP-SDE时序推断"], "#f3ecf9", "#6a2c91"),
        (830, 92, 176, 86, "第五/六篇 注意力与图网络", ["Ch12–14 RoPE/Transformer/ESM-2", "Ch15–16 谱GCN/WL/GATv2", "集合置换与图同构表达力"], "#fbeeee", "#a82e2e"),
    ]
    for x, y, w, h, t, s, fl, st in top_cards:
        c.card(x, y, w, h, t, s, fl, st)
    for x in [220, 416, 616, 816]:
        c.arrow(f"M{x} 135 H{x + 12}", "#1a2b4c", "arrN")

    c.zone(34, 192, 972, 76, "", "#ffffff", "#cfdbe8")
    c.text(520, 214, "贯穿全书的核心数据几何归纳偏置（Inductive Bias）映射轴", 11.8, "#1a2b4c", "middle", "700")
    biases = [
        "坐标轴异质表格 → GBDT / TabPFN",
        "局部平移基序 → 1D/2D CNN",
        "离散马尔可夫/长程门控 → LSTM / Mamba",
        "非均匀连续时序 → BINGO GP-SDE",
        "全连接集合/长序列 → Transformer",
        "非欧拓扑图/分子 → GCN / GATv2",
    ]
    for i, b in enumerate(biases):
        c.pill(116 + i * 161, 244, 152, 26, b, "#ecf1f8", "#1a2b4c", "#8fa8cb", 9.8)

    c.zone(18, 296, 1004, 232, "下半层：前沿复合基础模型、几何生成、可解释归因与严苛科学验证闭环（Ch17–Ch23 + Toolkit）", "#f9f7f2", "#dcd2be")
    bot_cards = [
        (34, 332, 232, 96, "Ch17 Bingo 跨物种必需基因架构", ["ESM-2残基演化表征提取", "蛋白接触图 + 多头GATv2", "嵌入空间对抗训练与零样本迁移"], "#f3ecf9", "#6a2c91"),
        (282, 332, 244, 96, "第七篇 Ch18–19 TabPFN v1/v2", ["SCM结构因果合成1亿先验数据集", "单次前向摊销贝叶斯ICL推断", "v2二维单元格行列交替注意力+随机词元"], "#e8effa", "#26538d"),
        (542, 332, 230, 96, "第八篇A Ch20–21 几何扩散折叠", ["VAE / 分数SDE扩散 / 条件流匹配", "三角乘法不等式与Pairformer", "AlphaFold3全原子扩散与PAE判读"], "#e8f5ee", "#1e6f50"),
        (788, 332, 218, 96, "第八篇B Ch22–23 可解释与防泄漏", ["博弈论SHAP / 积分梯度 / GNNExplainer", "MMseqs2同源/旁系同源泄漏阻断", "分布外泛化与保形预测置信集"], "#fef3e6", "#c25915"),
    ]
    for x, y, w, h, t, s, fl, st in bot_cards:
        c.card(x, y, w, h, t, s, fl, st)

    c.zone(34, 442, 972, 72, "", "#ffffff", "#dcd2be")
    c.text(520, 464, "三书联动实战场景（连接《植物免疫学》与《植物分子生物学》真实科研问题）", 11.8, "#1a2b4c", "middle", "700")
    cases = [
        "小样本抗病表型/代谢组预测(TabPFN)",
        "PTI/ETI非均匀时序调控网(BINGO)",
        "线虫/害虫RNAi必需基因筛选(Bingo)",
        "NLR/效应子基序扫描(BiLSTM/CNN)",
        "效应子-宿主靶标复合物(AlphaFold3)",
    ]
    for i, cs in enumerate(cases):
        c.pill(128 + i * 196, 492, 184, 25, cs, "#fdf6e7", "#7d460d", "#d8b07a", 9.9)
    c.footer("《现代AI架构原理》v1.0 · 从矩阵谱分解与贝叶斯积分直达 TabPFN v2、Bingo 与 AlphaFold3 的完整知识链路")
    c.save("overview-ai-architecture-landscape.svg")


def render_learning_intuition():
    c = Canvas(1040, 520, "样本规模 N、特征维度 p 与算力复杂度支配的现代AI架构选型相图", "导学定量直觉")
    c.zone(20, 60, 495, 420, "面板 A：表格与组学任务在 (N, p) 平面上的架构优势区", "#f5f8fc", "#c5d3e6")
    c.axes(76, 434, 405, 320, "训练样本量 log10(N)  [10¹ → 10⁷]", "特征维度 log10(p)  [10¹ → 10⁵]")
    c.rect(82, 126, 155, 130, "#fbeeee", "#a82e2e", 8, 0.88)
    c.text(160, 168, "高维小样本组学区 (p ≫ N)", 11.2, "#8c2020", "middle", "700")
    c.text(160, 188, "N = 30–500, p = 20,000", 10.2, "#4a2020", "middle", mono=True)
    c.text(160, 208, "ElasticNet / 稀疏Lasso", 10.5, "#8c2020", "middle", "700")
    c.text(160, 226, "先验降维 + TabPFN集成", 10.2, "#4a2020", "middle")

    c.rect(82, 268, 175, 158, "#e8effa", "#26538d", 8, 0.92)
    c.text(170, 315, "中小样本异质表格黄金区", 11.4, "#1a2b4c", "middle", "700")
    c.text(170, 336, "N = 50–10,000, p ≤ 500", 10.2, "#26416b", "middle", mono=True)
    c.text(170, 358, "TabPFN v2 (单次前向ICL)", 11, "#26538d", "middle", "700")
    c.text(170, 378, "近似精确贝叶斯后验预测", 10.2, "#26416b", "middle")

    c.rect(268, 220, 200, 206, "#e8f5ee", "#1e6f50", 8, 0.9)
    c.text(368, 286, "大规模结构化表格主导区", 11.4, "#15523a", "middle", "700")
    c.text(368, 307, "N = 10⁴–10⁷, 混合类别/缺失", 10.2, "#1e523d", "middle", mono=True)
    c.text(368, 330, "LightGBM / CatBoost / XGBoost", 10.8, "#1e6f50", "middle", "700")
    c.text(368, 352, "+ PLE嵌入残差MLP / TabICL", 10.2, "#1e523d", "middle")

    c.zone(530, 60, 490, 420, "面板 B：序列长度 L 增长时各核心算子的单层计算/显存渐近标度", "#f9f7f2", "#dcd2be")
    c.axes(586, 434, 405, 320, "序列或上下文长度 L  [10² → 10⁶]", "相对算力 / 显存开销 log10(Cost)")
    pts_attn = [(595 + t * 380, 425 - (t ** 1.85) * 295) for t in [i / 25 for i in range(26)]]
    pts_ssm = [(595 + t * 380, 425 - t * 185) for t in [i / 25 for i in range(26)]]
    pts_rnn = [(595 + t * 380, 410 - t * 155) for t in [i / 25 for i in range(26)]]
    c.polyline(pts_attn, "#a82e2e", 2.8)
    c.polyline(pts_ssm, "#26538d", 2.8)
    c.polyline(pts_rnn, "#1e6f50", 2.4, "6,4")
    c.text(855, 160, "标准自注意力 O(L²·d)", 11, "#a82e2e", "start", "700")
    c.text(855, 177, "全局任意对直连，长序列受限", 9.8, "#7d2424")
    c.text(835, 255, "Mamba / S4 状态空间 O(L·d)", 11, "#26538d", "start", "700")
    c.text(835, 272, "并行前缀扫描训练 + O(1)递推", 9.8, "#26416b")
    c.text(815, 330, "LSTM / BiLSTM 串行步 O(L·d²)", 11, "#1e6f50", "start", "700")
    c.text(815, 347, "时间步强串行依赖，门控保梯度", 9.8, "#1e523d")
    c.footer("没有脱离样本规模与数据几何的万能架构：归纳偏置与真实生成机制越匹配，样本效率越高（No-Free-Lunch 定理推论）")
    c.save("learning-compute-inductive-bias.svg")


def render_ch00():
    c = Canvas(1040, 490, "Ch00 奇异值分解（SVD）几何变换与反向模式自动微分（Reverse-Mode Autograd）", "线性代数与计算图底座")
    c.zone(20, 60, 450, 390, "面板 A：矩阵乘法 y = Ax = U Σ V⊤ x 的三步正交-拉伸几何分解", "#f5f8fc", "#c5d3e6")
    c.circle(105, 255, 52, "#ecf1f8", "#26538d")
    c.arrow("M105 255 L145 223", "#26538d", "arrB", 2)
    c.arrow("M105 255 L73 215", "#1e6f50", "arrG", 2)
    c.text(105, 330, "1. 输入单位球与右奇异基 V", 10.5, "#1a2b4c", "middle", "700")
    c.arrow("M166 255 H205", "#1a2b4c", "arrN", 2)
    c.text(185, 243, "V⊤旋转", 9.8, "#516075", "middle")

    c.lines.append('<ellipse cx="275" cy="255" rx="62" ry="30" fill="#fef3e6" stroke="#c25915" stroke-width="1.6"/>')
    c.line(213, 255, 337, 255, "#c25915", 1.5, "4,3")
    c.line(275, 225, 275, 285, "#c25915", 1.5, "4,3")
    c.text(275, 330, "2. 奇异值 Σ = diag(σ₁, σ₂) 轴向缩放", 10.5, "#8f3f0b", "middle", "700")
    c.text(275, 348, "条件数 κ(A) = σ_max / σ_min", 9.8, "#8f3f0b", "middle", mono=True)
    c.arrow("M344 255 H376", "#1a2b4c", "arrN", 2)
    c.text(360, 243, "U旋转", 9.8, "#516075", "middle")

    c.lines.append('<ellipse cx="418" cy="255" rx="55" ry="26" transform="rotate(-32 418 255)" fill="#e8f5ee" stroke="#1e6f50" stroke-width="1.6"/>')
    c.text(395, 388, "低秩截断 A_k = ∑_{i=1..k} σ_i u_i v_i⊤ (PCA / LoRA底座)", 10.2, "#1e6f50", "middle", "700")

    c.zone(488, 60, 532, 390, "面板 B：前向原值缓存（Primal Pass）与反向雅可比转置乘积（VJP）传播流", "#f9f7f2", "#dcd2be")
    nodes = [
        (520, 145, 92, 54, "输入与权重", ["X, W₁", "缓存激活值"], "#ecf1f8", "#26538d"),
        (648, 145, 102, 54, "仿射算子 z₁", ["z₁ = XW₁ + b₁", "保存 X 供反传"], "#ecf1f8", "#26538d"),
        (786, 145, 96, 54, "非线性门 h₁", ["h₁ = φ(z₁)", "保存 φ'(z₁)"], "#ecf1f8", "#26538d"),
        (914, 145, 88, 54, "标量损失 L", ["L ∈ ℝ¹", "∂L/∂L = 1"], "#fbeeee", "#a82e2e"),
    ]
    for x, y, w, h, t, s, fl, st in nodes:
        c.card(x, y, w, h, t, s, fl, st)
    for x1, x2 in [(612, 646), (750, 784), (882, 912)]:
        c.arrow(f"M{x1} 172 H{x2}", "#26538d", "arrB", 2)
    c.text(755, 125, "前向传播（Forward Pass）：计算函数值并将中间激活压入显存栈（Activation Memory）", 10.5, "#26538d", "middle", "700")

    bnodes = [
        (520, 295, 106, 62, "参数梯度累积", ["∇_W₁ L = X⊤ g_z₁", "∇_X L = g_z₁ W₁⊤"], "#fdf2f2", "#a82e2e", True),
        (660, 295, 108, 62, "仿射 VJP 节点", ["g_z₁ = g_h₁ ⊙ φ'(z₁)", "逐元素Hadamard积"], "#fdf2f2", "#a82e2e", True),
        (802, 295, 104, 62, "上游伴随向量", ["g_h₁ = ∂L/∂h₁", "无需显式构造J"], "#fdf2f2", "#a82e2e", True),
    ]
    for x, y, w, h, t, s, fl, st, m in bnodes:
        c.card(x, y, w, h, t, s, fl, st, mono_sub=m)
    c.arrow("M958 201 V326 H908", "#a82e2e", "arrR", 2.1, "5,3")
    c.arrow("M802 326 H770", "#a82e2e", "arrR", 2.1)
    c.arrow("M660 326 H628", "#a82e2e", "arrR", 2.1)
    c.text(755, 275, "反向模式自动微分（Backprop / VJP）：从标量输出左乘雅可比，时间开销仅为前向的 2–3 倍", 10.5, "#a82e2e", "middle", "700")
    c.text(755, 405, "显存瓶颈本质：训练显存主要消耗于前向缓存的中间激活张量（而非参数本身），催生梯度检查点与FlashAttention", 10, "#516075", "middle")
    c.footer("图 0.1 奇异值几何分解与反向模式自动微分（VJP）——现代深度学习框架（PyTorch / JAX）的计算基石")
    c.save("ch00-autograd-svd-computational-graph.svg")


def render_ch01():
    c = Canvas(1040, 490, "Ch01 点估计（MLE/MAP）与完整贝叶斯后验预测分布（PPD）积分对比", "TabPFN与BINGO的概率论根基")
    c.zone(20, 60, 485, 390, "面板 A：参数空间 θ 后验多峰不确定性如何边缘化为预测分布", "#f5f8fc", "#c5d3e6")
    c.card(42, 104, 195, 74, "先验分布 p(θ)", ["编码结构光滑性/稀疏性", "或SCM合成生成机制"], "#ecf1f8", "#26538d")
    c.card(284, 104, 198, 74, "观测数据似然 p(D_train | θ)", ["小样本下存在多个局部峰", "MLE易过拟合单一尖峰 θ̂"], "#fef3e6", "#c25915")
    c.arrow("M140 180 V218 H225", "#26538d", "arrB", 1.9)
    c.arrow("M383 180 V218 H298", "#c25915", "arrO", 1.9)
    c.card(145, 218, 235, 68, "参数后验 p(θ | D_train)", ["p(θ|D) ∝ p(D|θ)·p(θ)", "保留全部与证据相容的假说系综"], "#f3ecf9", "#6a2c91")
    c.arrow("M262 288 V324", "#6a2c91", "arrP", 2.2)
    c.card(68, 326, 390, 96, "贝叶斯后验预测分布（Posterior Predictive Distribution）", ["p(y_test | x_test, D_train) = ∫ p(y_test | x_test, θ) p(θ | D_train) dθ", "对所有参数假说按后验概率加权平均（消除单模型过度自信）", "TabPFN 直接用神经网络在单次前向中近似该积分结果"], "#e8f5ee", "#1e6f50")

    c.zone(522, 60, 498, 390, "面板 B：分布外（OOD）空白区间的点估计坍缩 vs 贝叶斯认知不确定性", "#f9f7f2", "#dcd2be")
    c.axes(574, 405, 412, 295, "输入特征 x（两侧含训练样本，中部为空白未采样区）", "预测类别概率 p(y = 1 | x)")
    c.line(574, 258, 986, 258, "#93a5be", 1.2, "4,4")
    c.text(972, 248, "p = 0.50 最大熵不确定线", 9.5, "#516075", "end")
    pts_mle = []
    pts_bayes = []
    band_top, band_bot = [], []
    for i in range(61):
        t = i / 60
        x = 582 + t * 392
        u = (t - 0.5) * 8
        p_mle = 1 / (1 + math.exp(-2.2 * u))
        uncert = math.exp(-((t - 0.5) / 0.16) ** 2) * 0.35 + (1 if t > 0.85 or t < 0.15 else 0) * 0.18
        p_b = 0.5 + (p_mle - 0.5) * (1 - 0.65 * math.exp(-((t - 0.5) / 0.17) ** 2))
        pts_mle.append((x, 400 - p_mle * 275))
        pts_bayes.append((x, 400 - p_b * 275))
        band_top.append((x, 400 - min(0.98, p_b + uncert) * 275))
        band_bot.append((x, 400 - max(0.02, p_b - uncert) * 275))
    c.polygon(band_top + list(reversed(band_bot)), "#cfe0f7", "none", 0.7)
    c.polyline(pts_mle, "#a82e2e", 2.4, "6,4")
    c.polyline(pts_bayes, "#26538d", 2.8)
    for sx in [615, 635, 655, 672]:
        c.circle(sx, 394, 4.2, "#26538d", "#1a2b4c")
    for sx in [875, 895, 915, 935]:
        c.circle(sx, 132, 4.2, "#1e6f50", "#1a2b4c")
    c.text(775, 165, "MLE单点网络：在无数据区仍给出99%虚假高置信", 10, "#a82e2e", "middle", "700")
    c.text(775, 336, "贝叶斯PPD均值回落至0.5，蓝色阴影展宽反映认知不确定性", 10, "#1a2b4c", "middle", "700")
    c.footer("图 1.1 参数积分边缘化原理与小样本/空白区间概率校准优势——理解先验拟合网络（PFN）的第一把钥匙")
    c.save("ch01-bayesian-posterior-predictive.svg")


def render_ch02():
    c = Canvas(1040, 490, "Ch02 病态曲率峡谷中的优化器轨迹（SGD vs AdamW）与表格旋转不变性陷阱", "随机优化与归纳偏置")
    c.zone(20, 60, 490, 390, "面板 A：高条件数损失峡谷中 SGD 震荡 vs AdamW 自适应二阶矩缩放", "#f5f8fc", "#c5d3e6")
    for rx, ry in [(200, 56), (150, 40), (100, 25), (52, 12)]:
        c.lines.append(f'<ellipse cx="320" cy="250" rx="{rx}" ry="{ry}" fill="none" stroke="#b9c9de" stroke-width="1.3"/>')
    c.circle(320, 250, 5, "#1e6f50", "#14223d")
    c.text(342, 254, "全局最优 θ*", 10.2, "#1e6f50", "start", "700")
    sgd_pts = [(95, 185), (125, 305), (155, 198), (185, 295), (215, 208), (242, 282), (268, 224)]
    adam_pts = [(95, 185), (138, 224), (188, 241), (242, 248), (288, 250), (316, 250)]
    c.polyline(sgd_pts, "#a82e2e", 2.2, "5,3")
    c.polyline(adam_pts, "#26538d", 2.8)
    c.text(195, 152, "SGD：垂直陡壁方向梯度过大来回震荡，沿谷底进展缓慢", 10.2, "#a82e2e", "middle", "700")
    c.text(235, 352, "AdamW：m̂_t / √(v̂_t + ε) 按坐标曲率归一化步长 + 解耦权重衰减 −ηλθ", 10.2, "#26538d", "middle", "700")

    c.zone(526, 60, 494, 390, "面板 B：为何旋转不变的普通 MLP 在含无关噪声特征的表格上劣于轴对齐模型", "#f9f7f2", "#dcd2be")
    c.axes(580, 405, 175, 240, "信息特征 x₁（如水杨酸阈值）", "无关噪声特征 x₂")
    c.rect(665, 170, 86, 232, "#e8f5ee", "none", 0, 0.7)
    c.line(665, 168, 665, 405, "#1e6f50", 2.6)
    c.text(668, 154, "轴对齐树分裂 x₁ > τ", 10.2, "#1e6f50", "middle", "700")
    c.text(668, 442, "树模型天然忽略无关轴 x₂", 10, "#1e6f50", "middle")

    c.axes(815, 405, 175, 240, "正交旋转后特征 u₁", "正交旋转后特征 u₂")
    c.line(835, 385, 965, 185, "#a82e2e", 2.4, "5,3")
    c.polyline([(830, 360), (865, 338), (892, 272), (935, 244), (968, 195)], "#26538d", 2.4)
    c.text(902, 154, "L2旋转不变MLP混淆噪声轴", 10.2, "#a82e2e", "middle", "700")
    c.text(902, 442, "Grinsztajn et al. (2022) 核心定理示意", 9.8, "#516075", "middle")
    c.footer("图 2.1 自适应二阶矩优化几何与表格数据的非旋转不变性（解释为何表格架构需专门设计列归纳偏置）")
    c.save("ch02-optimization-adamw-inductive-bias.svg")


def render_ch03():
    c = Canvas(1040, 500, "Ch03 高斯过程（GP）核函数后验收缩与结构因果模型（SCM）先验数据生成", "BINGO与TabPFN共享的非参数与因果底座")
    c.zone(20, 60, 485, 400, "面板 A：高斯过程 f(x) ∼ GP(0, k(x,x')) 在观测点处的后验均值与方差收缩", "#f5f8fc", "#c5d3e6")
    c.axes(70, 412, 405, 300, "连续时间或协变量 t / x", "隐状态函数 f(x)")
    obs_t = [0.12, 0.32, 0.68, 0.88]
    top_b, bot_b, mean_pts = [], [], []
    for i in range(81):
        t = i / 80
        x = 76 + t * 390
        mu = math.sin(t * 5.8) * 75
        min_d = min(abs(t - o) for o in obs_t)
        sd = 12 + 58 * (1 - math.exp(-(min_d / 0.11) ** 2))
        mean_pts.append((x, 265 - mu))
        top_b.append((x, 265 - mu - sd))
        bot_b.append((x, 265 - mu + sd))
    c.polygon(top_b + list(reversed(bot_b)), "#d5e3f7", "none", 0.78)
    c.polyline(mean_pts, "#26538d", 2.8)
    for o in obs_t:
        ox = 76 + o * 390
        oy = 265 - math.sin(o * 5.8) * 75
        c.circle(ox, oy, 5.2, "#a82e2e", "#ffffff")
    c.text(275, 118, "红点：稀疏含噪观测点；深蓝实线：后验均值 μ*(x)；浅蓝带：±2σ*(x) 置信带", 10.2, "#1a2b4c", "middle", "700")
    c.text(275, 450, "核矩阵求逆 O(N³) 瓶颈：精确优雅但难以直接扩展至数万样本", 10, "#516075", "middle")

    c.zone(522, 60, 498, 400, "面板 B：结构因果模型（SCM）采样合成异质表格数据集流程（TabPFN先验引擎）", "#f9f7f2", "#dcd2be")
    c.circle(605, 145, 24, "#ecf1f8", "#26538d", "Z₁")
    c.circle(735, 130, 24, "#ecf1f8", "#26538d", "X₁")
    c.circle(665, 232, 26, "#fbeeee", "#a82e2e", "Y")
    c.circle(805, 228, 24, "#ecf1f8", "#26538d", "X₂")
    c.circle(735, 315, 24, "#e8f5ee", "#1e6f50", "X₃")
    c.arrow("M628 140 L709 132", "#26538d", "arrB", 1.9)
    c.arrow("M619 166 L650 210", "#26538d", "arrB", 1.9)
    c.arrow("M718 149 L682 211", "#a82e2e", "arrR", 2.1)
    c.arrow("M754 146 L788 208", "#26538d", "arrB", 1.9)
    c.arrow("M686 248 L716 296", "#1e6f50", "arrG", 1.9)
    c.arrow("M788 248 L754 296", "#26538d", "arrB", 1.9)
    c.text(705, 98, "1. 随机采样有向无环因果图（DAG）与边函数 f_i（MLP/树/离散化）", 10.3, "#1a2b4c", "middle", "700")
    c.text(645, 355, "包含成因特征 X₁、混杂因子 Z₁、结果子节点 X₃（反因果特征）与对撞节点", 9.8, "#516075")

    c.arrow("M840 228 H875", "#1a2b4c", "arrN", 2.1)
    c.card(880, 148, 122, 165, "合成表格 D_syn", ["N 行 × p 列", "混合连续/类别列", "Kumaraswamy偏态", "缺失掩码 NaN", "目标列 y"], "#ffffff", "#26538d")
    c.text(770, 435, "2. 离线采样上亿个不同因果拓扑的 D_syn，训练 Transformer 一次性学会因果与统计推断", 10.2, "#26538d", "middle", "700")
    c.footer("图 3.1 高斯过程非参数函数先验（左）与结构因果模型合成表格先验（右）的双重数学机制")
    c.save("ch03-gp-scm-prior-generation.svg")


def render_ch04():
    c = Canvas(1040, 480, "Ch04 高维组学（p ≫ N）中的 L1/L2 正则化几何与核支持向量机最大间隔超平面", "稀疏特征选择与凸对偶")
    c.zone(20, 60, 490, 380, "面板 A：L1 菱形球尖角诱导精确零解（Lasso）vs L2 圆球各向收缩（Ridge）", "#f5f8fc", "#c5d3e6")
    c.axes(145, 360, 160, 190, "权重 w₁", "权重 w₂")
    c.polygon([(145, 245), (205, 305), (145, 365), (85, 305)], "#e8f5ee", "#1e6f50", 0.85)
    c.lines.append('<ellipse cx="228" cy="202" rx="68" ry="32" transform="rotate(-28 228 202)" fill="none" stroke="#a82e2e" stroke-width="1.8"/>')
    c.lines.append('<ellipse cx="228" cy="202" rx="102" ry="48" transform="rotate(-28 228 202)" fill="none" stroke="#a82e2e" stroke-width="1.5"/>')
    c.circle(145, 245, 5.5, "#a82e2e", "#ffffff")
    c.text(145, 412, "L1 约束 |w₁|+|w₂| ≤ t 切于坐标轴顶点 (w₁=0)", 10.2, "#1e6f50", "middle", "700")

    c.axes(375, 360, 115, 190, "w₁", "w₂")
    c.circle(375, 305, 54, "#ecf1f8", "#26538d")
    c.lines.append('<ellipse cx="436" cy="212" rx="78" ry="36" transform="rotate(-28 436 212)" fill="none" stroke="#a82e2e" stroke-width="1.6"/>')
    c.circle(404, 259, 5.5, "#26538d", "#ffffff")
    c.text(405, 412, "L2 圆球光滑相切 (w₁≠0, w₂≠0 共线均摊)", 10.2, "#26538d", "middle", "700")

    c.zone(528, 60, 492, 380, "面板 B：核技巧 K(x_i, x_j) = ⟨φ(x_i), φ(x_j)⟩ 与最大间隔支持向量（2 / ‖w‖）", "#f9f7f2", "#dcd2be")
    c.axes(585, 390, 390, 280, "高维再生核希尔伯特空间投影轴 φ₁(x)", "φ₂(x)")
    c.line(625, 375, 925, 135, "#1a2b4c", 2.6)
    c.line(600, 355, 900, 115, "#26538d", 1.5, "6,4")
    c.line(650, 395, 950, 155, "#a82e2e", 1.5, "6,4")
    for px, py in [(645, 285), (685, 245), (750, 228), (620, 230)]:
        c.circle(px, py, 5.5, "#26538d", "#1a2b4c")
    for nx, ny in [(805, 272), (855, 232), (890, 280), (835, 325)]:
        c.circle(nx, ny, 5.5, "#fbeeee", "#a82e2e")
    c.circle(750, 228, 9.5, "none", "#26538d")
    c.circle(805, 272, 9.5, "none", "#a82e2e")
    c.text(785, 118, "仅间隔边界上的支持向量满足拉格朗日乘子 α_i > 0，稀疏决定决策面", 10.3, "#1a2b4c", "middle", "700")
    c.text(785, 425, "ElasticNet (α‖w‖₁ + (1−α)‖w‖₂²) 兼具组效应共选与稀疏筛选，是全基因组选择(GS)核心基线", 10, "#516075", "middle")
    c.footer("图 4.1 L1/L2 范数球等值线相切几何与再生核空间最大间隔分类原理")
    c.save("ch04-lasso-ridge-svm-geometry.svg")


def render_ch05():
    c = Canvas(1040, 495, "Ch05 梯度提升决策树（XGBoost / LightGBM / CatBoost）函数空间二阶残差拟合", "结构化表格黄金基线")
    c.zone(20, 60, 520, 395, "面板 A：函数空间加法模型 F_m(x) = F_{m-1}(x) + η·f_m(x) 与二阶泰勒分裂增益", "#f5f8fc", "#c5d3e6")
    trees = [
        (38, 108, 142, 118, "第 1 棵树 f₁(x)", ["拟合初始一阶梯度 g_i", "与二阶海森曲率 h_i", "叶权 w* = −G/(H+λ)"], "#ecf1f8", "#26538d"),
        (206, 108, 142, 118, "第 2 棵树 f₂(x)", ["针对残差重新计算", "g_i^(2) = ∂l/∂ŷ^(1)", "修正首棵树欠拟合区"], "#e8f5ee", "#1e6f50"),
        (374, 108, 146, 118, "第 M 棵树 f_M(x)", ["收缩步长 η = 0.03–0.1", "列采样 + 叶数惩罚 γT", "汇总输出 ∑ η f_m(x)"], "#fef3e6", "#c25915"),
    ]
    for x, y, w, h, t, s, fl, st in trees:
        c.card(x, y, w, h, t, s, fl, st)
    c.text(193, 168, "＋", 18, "#1a2b4c", "middle", "700")
    c.text(361, 168, "＋…＋", 14, "#1a2b4c", "middle", "700")
    c.card(38, 254, 482, 178, "三大现代 GBDT 引擎的核心架构差异", [
        "1. XGBoost：精确/分位数直方图切分 + 缺失值默认最优流向学习 + 精确二阶增益公式：",
        "   Gain = ½ [ G_L²/(H_L+λ) + G_R²/(H_R+λ) − (G_L+G_R)²/(H_L+H_R+λ) ] − γ",
        "2. LightGBM：单边梯度采样（GOSS 保留大梯度样本）+ 互斥特征捆绑（EFB）+ Leaf-wise深生长",
        "3. CatBoost：对称完全二叉树（Oblivious Trees 防过拟合且SIMD极速推理）+ 有序目标统计防目标泄漏",
    ], "#ffffff", "#26538d")

    c.zone(556, 60, 464, 395, "面板 B：阶跃阈值型生物响应函数上的树分裂 vs 光滑神经网络拟合", "#f9f7f2", "#dcd2be")
    c.axes(608, 405, 380, 290, "基因表达或代谢物特征浓度 x", "表型响应值 y")
    step_pts = [(615, 365), (725, 365), (725, 210), (845, 210), (845, 145), (975, 145)]
    nn_pts = [(615 + i * 9, 365 - 220 / (1 + math.exp(-(i - 18) * 0.25)) + math.sin(i * 0.6) * 8) for i in range(41)]
    c.polyline(step_pts, "#1e6f50", 3.0)
    c.polyline(nn_pts, "#a82e2e", 2.2, "6,4")
    c.text(790, 122, "绿实线：树模型天然贴合不连续阶跃阈值边界", 10.3, "#1e6f50", "middle", "700")
    c.text(790, 392, "红虚线：标准光滑MLP过度平滑突变边缘，且在树叶区间外无法线性外推", 9.8, "#a82e2e", "middle")
    c.footer("图 5.1 GBDT 二阶泰勒函数空间提升原理与三代工业级树架构演化脉络")
    c.save("ch05-gbdt-xgboost-lightgbm.svg")


def render_ch06():
    c = Canvas(1040, 490, "Ch06 数值特征分段线性/周期嵌入（PLE）、归一化层几何与 Pre-LN 残差梯度高速公路", "现代深度网络基础积木")
    c.zone(20, 60, 330, 390, "面板 A：标量数值嵌入缓解 MLP 低频偏置", "#f5f8fc", "#c5d3e6")
    c.card(42, 106, 286, 64, "原始标量 x_j ∈ ℝ¹", ["直接送入线性层易丢失高频阈值细节"], "#fbeeee", "#a82e2e")
    c.arrow("M185 172 V204", "#26538d", "arrB", 2)
    c.card(42, 206, 286, 98, "PLE / 周期傅里叶数值编码", ["[sin(2π c₁ x_j), cos(2π c₁ x_j), ...]", "或分位数分箱分段线性向量 e_j ∈ ℝ^d", "使后续线性层具备精细区间分辨力"], "#ecf1f8", "#26538d")
    c.arrow("M185 306 V338", "#1e6f50", "arrG", 2)
    c.card(42, 340, 286, 82, "门控前馈层 SwiGLU", ["SwiGLU(x) = (Swish(xW_g) ⊙ xW_v) W_o", "双线性门控显著提升特征交互容量"], "#e8f5ee", "#1e6f50")

    c.zone(366, 60, 318, 390, "面板 B：BatchNorm vs LayerNorm / RMSNorm", "#f9f7f2", "#dcd2be")
    c.text(525, 110, "输入激活张量 (Batch N × Tokens L × Dim d)", 10.3, "#1a2b4c", "middle", "700")
    for r in range(4):
        for col in range(5):
            fill_bn = "#f9dec9" if col == 1 else "#ffffff"
            c.rect(400 + col * 22, 132 + r * 22, 20, 20, fill_bn, "#8c9db5", 2)
    c.text(455, 240, "BatchNorm：跨样本 N 统计", 10.2, "#c25915", "middle", "700")
    c.text(455, 257, "小batch或变长序列下失稳", 9.6, "#516075", "middle")

    for r in range(4):
        for col in range(5):
            fill_ln = "#d4e3f7" if r == 1 else "#ffffff"
            c.rect(545 + col * 22, 132 + r * 22, 20, 20, fill_ln, "#8c9db5", 2)
    c.text(600, 240, "LayerNorm / RMSNorm", 10.2, "#26538d", "middle", "700")
    c.text(600, 257, "单词元内跨通道 d 独立归一化", 9.6, "#516075", "middle")
    c.card(386, 290, 278, 132, "RMSNorm 精简公式（LLaMA/现代架构标配）", [
        "RMS(x) = √( (1/d) ∑_{i=1..d} x_i² + ε )",
        "y = (x / RMS(x)) ⊙ γ",
        "省去均值中心化，算子带宽开销降低约 30%",
    ], "#ffffff", "#26538d")

    c.zone(700, 60, 320, 390, "面板 C：Pre-LN 恒等残差梯度直通主干", "#f5f8fc", "#c5d3e6")
    c.line(765, 102, 765, 415, "#1e6f50", 3.4)
    c.arrow("M765 102 V415", "#1e6f50", "arrG", 3.2)
    c.arrow("M765 140 H835 V172", "#26538d", "arrB", 1.8)
    c.card(792, 174, 198, 56, "RMSNorm → Attention / MLP", ["子层变换 F_l(LN(x_l))"], "#ecf1f8", "#26538d")
    c.arrow("M891 232 V275 H777", "#26538d", "arrB", 1.8)
    c.circle(765, 275, 11, "#e8f5ee", "#1e6f50", "+")
    c.text(875, 342, "∂x_L / ∂x_l = I + ∑ ∂F / ∂x_l", 10.8, "#1e6f50", "middle", "700", mono=True)
    c.text(875, 366, "单位矩阵 I 保底：百层深网梯度不归零", 10, "#1a2b4c", "middle")
    c.text(875, 388, "Pre-LN 无需漫长预热即可稳定收敛", 9.8, "#516075", "middle")
    c.footer("图 6.1 数值特征高频编码、通道级归一化与 Pre-LN 恒等残差流的协同稳定机制")
    c.save("ch06-ple-layernorm-residual-highway.svg")


def render_ch07():
    c = Canvas(1040, 480, "Ch07 一维卷积核与位置权重矩阵（PWM）等价性及指数空洞卷积感受野扩张", "平移等变性与局部基序检测")
    c.zone(20, 60, 490, 380, "面板 A：1D 卷积核滑窗扫描 DNA / 蛋白质序列捕获保守功能基序", "#f5f8fc", "#c5d3e6")
    seq = ["T", "T", "G", "A", "C", "T", "A", "A", "G", "C"]
    for i, base in enumerate(seq):
        hi = 2 <= i <= 7
        c.rect(48 + i * 42, 120, 36, 36, "#fef3e6" if hi else "#ffffff", "#c25915" if hi else "#9fb3cf", 4)
        c.text(66 + i * 42, 143, base, 13, "#8f3f0b" if hi else "#36465e", "middle", "700", mono=True)
    c.text(255, 106, "输入独热编码序列 X ∈ {0,1}^{4×L}（高亮：植物 WRKY 转录因子识别的 W-box TTGACT）", 10, "#1a2b4c", "middle", "700")
    c.rect(132, 178, 246, 68, "#ecf1f8", "#26538d", 8)
    c.text(255, 203, "共享卷积核权重 W ∈ ℝ^{4×k}  (等价于可学习 PWM)", 10.6, "#1a2b4c", "middle", "700")
    c.text(255, 226, "(X * W)_t = ∑_{m=0..k-1} ⟨X_{:,t+m}, W_{:,m}⟩ + b", 10.3, "#26538d", "middle", mono=True)
    c.arrow("M132 158 L165 176", "#c25915", "arrO", 1.8)
    c.arrow("M378 158 L345 176", "#c25915", "arrO", 1.8)
    c.arrow("M255 248 V288", "#1e6f50", "arrG", 2.2)
    c.card(72, 292, 366, 118, "平移等变性（Translation Equivariance）定理", [
        "若基序在序列中向右平移 Δ 个碱基：T_Δ(X) * W = T_Δ(X * W)",
        "无论 W-box 或信号肽切割位点出现在何处，同一组参数均可激活响应",
        "参数量仅与核宽 k 相关，而与全序列长度 L 无关，样本效率极高",
    ], "#e8f5ee", "#1e6f50")

    c.zone(528, 60, 492, 380, "面板 B：空洞率 d = 1, 2, 4... 的空洞卷积（Dilated Conv）指数扩展感受野", "#f9f7f2", "#dcd2be")
    layers = [
        (360, "输入碱基序列层 (L 位置)", 0),
        (285, "第 1 层 (d = 1, k = 3, 感受野 = 3)", 1),
        (210, "第 2 层 (d = 2, k = 3, 感受野 = 7)", 2),
        (135, "第 3 层 (d = 4, k = 3, 感受野 = 15)", 4),
    ]
    xs = [565 + i * 28 for i in range(15)]
    for y, lbl, _ in layers:
        for x in xs:
            c.circle(x, y, 6.5, "#ecf1f8", "#26538d")
        c.text(565, y - 16, lbl, 9.8, "#1a2b4c", "start", "700")
    center = 7
    for step, y_hi, y_lo in [(4, 135, 210), (2, 210, 285), (1, 285, 360)]:
        parents = [center] if step == 4 else ([center - 4, center, center + 4] if step == 2 else [center - 6, center - 4, center - 2, center, center + 2, center + 4, center + 6])
        for p in parents:
            for delta in (-step, 0, step):
                if 0 <= p + delta < 15:
                    c.line(xs[p], y_hi + 7, xs[p + delta], y_lo - 7, "#a82e2e", 1.4)
    c.circle(xs[center], 135, 8, "#fbeeee", "#a82e2e")
    c.text(774, 414, "感受野 R_L = 1 + (k − 1)·(2^L − 1)：仅十余层即可覆盖数十 kb 远端增强子与剪接位点（SpliceAI / Basenji）", 9.8, "#516075", "middle")
    c.footer("图 7.1 局部权重共享基序扫描与空洞残差卷积无池化长程感受野扩张")
    c.save("ch07-dilated-conv-motif-equivariance.svg")


def render_ch08():
    c = Canvas(1040, 485, "Ch08 循环神经网络（RNN）随时间反向传播（BPTT）与雅可比连乘梯度消失/爆炸", "为何朴素RNN无法记忆长序列")
    c.zone(20, 60, 520, 385, "面板 A：时间展开计算图与跨时间步雅可比连乘链 ∂h_T / ∂h_t", "#f5f8fc", "#c5d3e6")
    steps = [(65, "t = 1"), (195, "t = 2"), (325, "t = …"), (445, "t = T")]
    for sx, lbl in steps:
        c.circle(sx, 240, 26, "#ecf1f8", "#26538d", f"h({lbl[-1]})")
        c.rect(sx - 22, 330, 44, 30, "#ffffff", "#6b84ab", 5)
        c.text(sx, 349, f"x({lbl[-1]})", 10.2, "#1a2b4c", "middle", mono=True)
        c.arrow(f"M{sx} 330 V268", "#26538d", "arrB", 1.7)
    c.card(402, 115, 88, 46, "损失 L_T", ["∂L_T/∂h_T"], "#fbeeee", "#a82e2e")
    c.arrow("M445 212 V163", "#26538d", "arrB", 1.8)
    for x1, x2 in [(93, 167), (223, 297), (353, 417)]:
        c.arrow(f"M{x1} 232 H{x2}", "#26538d", "arrB", 2.0)
        c.text((x1 + x2) / 2, 222, "W_hh", 9.8, "#26538d", "middle", mono=True)
        c.arrow(f"M{x2} 250 H{x1}", "#a82e2e", "arrR", 2.0, "5,3")
    c.card(42, 380, 476, 52, "连乘链：∂h_T / ∂h_1 = ∏_{k=2..T} diag(1 − tanh²(z_k)) · W_hh⊤", [
        "同一循环权重矩阵 W_hh 在反向路径上被重复连乘 (T − 1) 次",
    ], "#fdf2f2", "#a82e2e", mono_sub=False)

    c.zone(556, 60, 464, 385, "面板 B：最大奇异值 σ_max(W_hh) 决定的指数级梯度消亡与爆炸分岔", "#f9f7f2", "#dcd2be")
    c.axes(612, 395, 375, 285, "回溯时间跨度 Δt = T − t  [0 → 100 步]", "梯度范数 ‖∂h_T / ∂h_t‖")
    exp_up = [(618 + i * 5.2, max(112, 315 - (1.038 ** i - 1) * 32)) for i in range(42)]
    crit = [(618 + i * 8.8, 315) for i in range(41)]
    exp_dn = [(618 + i * 8.8, 392 - 77 * (0.91 ** i)) for i in range(41)]
    c.polyline(exp_up, "#a82e2e", 2.6)
    c.polyline(crit, "#1e6f50", 2.2, "6,4")
    c.polyline(exp_dn, "#26538d", 2.8)
    c.text(835, 138, "σ_max > 1：梯度指数爆炸 → NaN崩溃", 10.3, "#a82e2e", "middle", "700")
    c.text(835, 156, "（可用梯度范数裁剪 Gradient Clipping 缓解）", 9.6, "#7d2424", "middle")
    c.text(855, 304, "恒等极限 σ = 1（门控恒定误差流目标）", 10.2, "#1e6f50", "middle", "700")
    c.text(845, 374, "σ_max · γ_tanh < 1：梯度指数消失 → 遗忘远端信号", 10.3, "#26538d", "middle", "700")
    c.footer("图 8.1 随时间反向传播（BPTT）的重复矩阵连乘瓶颈——直接催生 LSTM 恒定误差旋转木马设计")
    c.save("ch08-rnn-bptt-jacobian-spectrum.svg")


def render_ch09():
    c = Canvas(1040, 515, "Ch09 LSTM 恒定误差旋转木马（CEC）三门控微电路与双向 BiLSTM 序列融合架构", "序列门控经典基石")
    c.zone(20, 60, 575, 415, "面板 A：LSTM 单元内部加法细胞状态主干（Cell State c_t）与三道 Sigmoid 门", "#f5f8fc", "#c5d3e6")
    c.arrow("M44 132 H568", "#1e6f50", "arrG", 3.6)
    c.text(55, 116, "c_{t-1} 细胞记忆高速公路（加法更新无矩阵连乘）", 10.6, "#1e6f50", "start", "700")
    c.text(555, 116, "c_t", 11.5, "#1e6f50", "end", "700", mono=True)

    c.circle(175, 132, 14, "#fbeeee", "#a82e2e", "⊙")
    c.circle(345, 132, 14, "#e8f5ee", "#1e6f50", "+")
    c.circle(345, 208, 13, "#ecf1f8", "#26538d", "⊙")
    c.rect(455, 166, 52, 26, "#fef3e6", "#c25915", 6)
    c.text(481, 183, "tanh", 10.2, "#8f3f0b", "middle", "700", mono=True)
    c.circle(481, 236, 13, "#f3ecf9", "#6a2c91", "⊙")

    gates = [
        (133, 292, 84, 54, "遗忘门 f_t", ["σ(W_f[h,x]+b_f)", "b_f≈+1 保记忆"], "#fbeeee", "#a82e2e"),
        (246, 292, 84, 54, "输入门 i_t", ["σ(W_i[h,x]+b_i)", "写入比例门控"], "#ecf1f8", "#26538d"),
        (344, 292, 88, 54, "候选态 g_t", ["tanh(W_g[h,x])", "新信息内容"], "#fef3e6", "#c25915"),
        (444, 292, 84, 54, "输出门 o_t", ["σ(W_o[h,x]+b_o)", "对外暴露门控"], "#f3ecf9", "#6a2c91"),
    ]
    for x, y, w, h, t, s, fl, st in gates:
        c.card(x, y, w, h, t, s, fl, st)
    c.arrow("M175 292 V148", "#a82e2e", "arrR", 1.8)
    c.arrow("M288 292 V208 H330", "#26538d", "arrB", 1.8)
    c.arrow("M388 292 V208 H360", "#c25915", "arrO", 1.8)
    c.arrow("M345 194 V148", "#1e6f50", "arrG", 2.0)
    c.arrow("M481 132 V164", "#1e6f50", "arrG", 1.8)
    c.arrow("M481 193 V221", "#c25915", "arrO", 1.8)
    c.arrow("M486 292 V251", "#6a2c91", "arrP", 1.8)
    c.arrow("M495 236 H568", "#6a2c91", "arrP", 2.4)
    c.text(566, 226, "隐状态 h_t", 10.8, "#6a2c91", "end", "700")
    c.line(60, 385, 535, 385, "#26538d", 2.2)
    c.text(305, 406, "拼接输入 [h_{t-1}, x_t] 广播送入四组仿射门控；核心梯度 ∂c_t / ∂c_{t-1} ≈ f_t ∈ (0,1)", 10.2, "#1a2b4c", "middle", "700")
    c.text(305, 452, "GRU 精简变体：合并 c_t 与 h_t，以更新门 z_t 耦合遗忘与写入 h_t = (1−z_t)⊙h_{t-1} + z_t⊙h̃_t", 9.8, "#516075", "middle")

    c.zone(610, 60, 410, 415, "面板 B：双向 BiLSTM 全序列上下文拼合与因果边界", "#f9f7f2", "#dcd2be")
    toks = ["Met₁", "Arg₂", "…", "Lys_t", "…", "Val_L"]
    for i, tk in enumerate(toks):
        cx = 648 + i * 64
        c.rect(cx - 24, 372, 48, 28, "#ffffff", "#6b84ab", 5)
        c.text(cx, 390, tk, 9.8, "#1a2b4c", "middle", mono=True)
        c.circle(cx, 295, 17, "#ecf1f8", "#26538d", "→")
        c.circle(cx, 218, 17, "#f3ecf9", "#6a2c91", "←")
        c.arrow(f"M{cx} 372 V314", "#26538d", "arrB", 1.4)
        c.arrow(f"M{cx} 276 V154", "#26538d", "arrB", 1.3, "3,2")
        c.arrow(f"M{cx} 200 V154", "#6a2c91", "arrP", 1.3)
        if i < 5:
            c.arrow(f"M{cx + 18} 295 H{cx + 45}", "#26538d", "arrB", 1.8)
            c.arrow(f"M{cx + 45} 218 H{cx + 18}", "#6a2c91", "arrP", 1.8)
    c.card(632, 102, 366, 50, "双向拼接表征 h_t = [ h⃗_t ∥ h⃖_t ] ∈ ℝ^{2d}", [
        "同时聚合氨基端（N→C）与羧基端（C→N）完整序列环境",
    ], "#e8f5ee", "#1e6f50")
    c.card(632, 416, 366, 46, "严禁越界：完整蛋白/DNA序列标注合法；因果时序预测禁用（泄漏未来）", [], "#fbeeee", "#a82e2e")
    c.footer("图 9.1 LSTM 恒定误差旋转木马加法门控方程与双向 BiLSTM 生物序列特征提取拓扑")
    c.save("ch09-lstm-cec-gru-bilstm.svg")


def render_ch10():
    c = Canvas(1040, 480, "Ch10 结构化状态空间模型（S4）双模态等价与 Mamba 输入依赖选择性扫描机制", "线性复杂度长序列架构")
    c.zone(20, 60, 490, 380, "面板 A：连续 ODE 零阶保持（ZOH）离散化后的卷积/循环双模态对偶", "#f5f8fc", "#c5d3e6")
    c.card(42, 104, 446, 68, "连续时间线性状态空间方程（HiPPO 正交多项式记忆矩阵 A）", [
        "h'(t) = A h(t) + B x(t),     y(t) = C h(t)",
        "经步长 Δ 离散化：Ā = exp(ΔA),   B̄ = (ΔA)⁻¹(exp(ΔA) − I)·ΔB",
    ], "#ecf1f8", "#26538d")
    c.arrow("M155 174 V216", "#1e6f50", "arrG", 2)
    c.arrow("M375 174 V216", "#c25915", "arrO", 2)
    c.card(42, 218, 212, 118, "训练态：全局卷积模式", [
        "K̄ = (CB̄, CĀB̄, ..., CĀ^{L-1}B̄)",
        "y = x * K̄  (FFT 加速)",
        "O(L log L) 全序列并行训练",
    ], "#e8f5ee", "#1e6f50")
    c.card(276, 218, 212, 118, "推理态：自回归循环模式", [
        "h_t = Ā h_{t-1} + B̄ x_t",
        "y_t = C h_t",
        "每步 O(1) 显存，无需KV缓存",
    ], "#fef3e6", "#c25915")
    c.text(265, 388, "S4 局限：时不变常数 (Ā, B̄, C) 无法像门控网络那样按当前词元内容主动丢弃噪声", 10, "#a82e2e", "middle", "700")

    c.zone(528, 60, 492, 380, "面板 B：Mamba 选择性状态空间（Selective SSM）与硬件感知并行关联扫描", "#f9f7f2", "#dcd2be")
    c.card(552, 104, 444, 86, "令参数成为当前输入 x_t 的函数（恢复广义门控选择能力）", [
        "Δ_t = softplus(W_Δ x_t + b_Δ),    B_t = W_B x_t,    C_t = W_C x_t",
        "当 Δ_t → ∞：Ā_t = exp(Δ_t A) → 0（重置隐状态并专注写入当前关键外显子/基序）",
        "当 Δ_t → 0：Ā_t → I，B̄_t → 0（忽略当前内含子背景噪声，无损保持历史记忆）",
    ], "#f3ecf9", "#6a2c91")
    c.arrow("M774 192 V228", "#6a2c91", "arrP", 2.1)
    c.card(552, 230, 444, 102, "GPU 片上 SRAM 融合核（避免 HBM 显存物化 B×L×d×N 中间状态）", [
        "1. 从高带宽显存（HBM）读取投影输入 (Δ, A, B, C) 至高速片上 SRAM",
        "2. 在 SRAM 内执行离散化与 Blelloch 并行前缀关联扫描（Associative Scan, O(L)）",
        "3. 仅将压缩后的输出 y ∈ ℝ^{B×L×d} 写回 HBM，配合重计算实现超长基因组建模",
    ], "#ecf1f8", "#26538d")
    c.text(774, 388, "生物基因组延伸：双向等变 Mamba（Caduceus）实现百万碱基单核苷酸分辨率调控建模", 10, "#1e6f50", "middle", "700")
    c.footer("图 10.1 线性时不变 S4 双模态等价性与 Mamba 输入依赖步长门控 Δ_t 的硬件感知扫描")
    c.save("ch10-ssm-s4-selective-mamba.svg")


def render_ch11():
    c = Canvas(1040, 505, "Ch11 BINGO 高斯过程动力学模型（GP-SDE）：非均匀时序转录组基因调控网络贝叶斯推断", "Aijo et al. (2018) 架构解析")
    c.zone(20, 60, 495, 405, "面板 A：非均匀采样含噪观测 y(t_k) 到连续隐轨迹 x(t) 的随机微分方程耦合", "#f5f8fc", "#c5d3e6")
    c.axes(72, 345, 410, 220, "植物侵染后非均匀采样时间点 t = {0, 0.5, 1, 3, 6, 12, 24 h}", "隐状态转录本浓度 x_i(t)")
    t_pts, top_b, bot_b = [], [], []
    for i in range(71):
        t = i / 70
        x = 78 + t * 395
        val = 140 * math.exp(-((t - 0.28) / 0.22) ** 2) + 55 * math.exp(-((t - 0.75) / 0.2) ** 2)
        t_pts.append((x, 330 - val))
        top_b.append((x, 330 - val - 18))
        bot_b.append((x, 330 - val + 18))
    c.polygon(top_b + list(reversed(bot_b)), "#d9e6f7", "none", 0.8)
    c.polyline(t_pts, "#26538d", 2.7)
    for tk in [0.02, 0.08, 0.16, 0.29, 0.48, 0.72, 0.96]:
        ox = 78 + tk * 395
        val = 140 * math.exp(-((tk - 0.28) / 0.22) ** 2) + 55 * math.exp(-((tk - 0.75) / 0.2) ** 2)
        c.circle(ox, 330 - val + (9 if int(tk * 100) % 2 else -8), 4.8, "#a82e2e", "#ffffff")
    c.card(42, 376, 452, 74, "BINGO 两层生成式状态空间方程", [
        "动力学方程：dx(t) = f(x(t), u(t)) dt + G dW(t),   其中 f_i ∼ GP(m_i, k_i)",
        "观测方程：y(t_k) = x(t_k) + v_k,   v_k ∼ N(0, R)（无需等间隔时间步假定）",
    ], "#ffffff", "#26538d")

    c.zone(532, 60, 488, 405, "面板 B：ARD 核超参数 β_{i,j} 与 MCMC 后验有向调控网络边概率输出", "#f9f7f2", "#dcd2be")
    c.card(554, 102, 444, 96, "自动相关性判定（ARD）平方指数协方差核直接编码有向边权重", [
        "k_i(x, x') = α_i · exp( −½ ∑_{j=1..G} β_{i,j} · (x_j − x'_j)² )",
        "若 β_{i,j} = 0：基因 j 的波动完全不改变 dx_i/dt（无直接调控边 j ↛ i）",
        "对每个潜在调节子赋稀疏 Bernoulli-Gamma 尖峰平板先验抑制伪相关",
    ], "#f3ecf9", "#6a2c91")
    c.arrow("M776 200 V232", "#6a2c91", "arrP", 2)
    c.card(554, 234, 212, 92, "Crank-Nicolson 轨迹采样", ["在函数空间高效提议连续轨迹", "结合敲除/过表达干预约束"], "#ecf1f8", "#26538d")
    c.card(786, 234, 212, 92, "MCMC 超参数边缘化", ["统计后验样本中 z_{i,j}=1 频率", "输出校准的有向边后验概率 P"], "#e8f5ee", "#1e6f50")
    c.circle(635, 398, 22, "#fef3e6", "#c25915", "WRKY")
    c.circle(776, 372, 22, "#ecf1f8", "#26538d", "ICS1")
    c.circle(776, 428, 22, "#ecf1f8", "#26538d", "PR1")
    c.circle(915, 398, 22, "#fbeeee", "#a82e2e", "JAZ")
    c.arrow("M657 392 L752 376", "#1e6f50", "arrG", 2.5)
    c.text(704, 374, "P=0.94", 9.5, "#1e6f50", "middle", "700")
    c.arrow("M798 378 L893 394", "#a82e2e", "inhR", 2.0, "4,3")
    c.text(848, 376, "P=0.78", 9.5, "#a82e2e", "middle", "700")
    c.arrow("M776 395 V404", "#26538d", "arrB", 2.0)
    c.footer("图 11.1 BINGO 算法核心：以连续时间高斯过程动力学模型克服稀疏时序失真并量化有向调控置信度")
    c.save("ch11-bingo-gp-sde-network-inference.svg")


def render_ch12():
    c = Canvas(1040, 495, "Ch12 缩放点积多头注意力、旋转位置编码（RoPE）与集合置换不变性定理", "Transformer与TabPFN的核心算子")
    c.zone(20, 60, 355, 395, "面板 A：Scaled Dot-Product 温度缩放防饱和", "#f5f8fc", "#c5d3e6")
    c.card(46, 102, 92, 46, "Q = XW_Q", ["ℝ^{L×d_k}"], "#ecf1f8", "#26538d")
    c.card(152, 102, 92, 46, "K = XW_K", ["ℝ^{L×d_k}"], "#ecf1f8", "#26538d")
    c.card(258, 102, 92, 46, "V = XW_V", ["ℝ^{L×d_v}"], "#e8f5ee", "#1e6f50")
    c.arrow("M92 150 V186 H132", "#26538d", "arrB", 1.8)
    c.arrow("M198 150 V186 H162", "#26538d", "arrB", 1.8)
    c.card(66, 188, 162, 54, "点积与方差归一化", ["S = Q K⊤ / √d_k"], "#fef3e6", "#c25915", mono_sub=True)
    c.arrow("M147 244 V276", "#c25915", "arrO", 1.8)
    c.card(66, 278, 162, 52, "掩码与行 Softmax", ["A = softmax(S + M)"], "#f3ecf9", "#6a2c91", mono_sub=True)
    c.arrow("M147 332 V368 H192", "#6a2c91", "arrP", 1.8)
    c.arrow("M304 150 V368 H242", "#1e6f50", "arrG", 1.8)
    c.card(88, 370, 220, 62, "加权凸组合输出 A·V", ["若不除以 √d_k：点积方差为 d_k", "导致 Softmax 落入梯度归零饱和区"], "#ffffff", "#26538d")

    c.zone(390, 60, 305, 395, "面板 B：RoPE 复平面旋转编码相对距离", "#f9f7f2", "#dcd2be")
    c.circle(542, 215, 76, "#ffffff", "#8fa8cb")
    c.line(455, 215, 630, 215, "#cbd6e6", 1.2)
    c.line(542, 130, 542, 300, "#cbd6e6", 1.2)
    c.arrow("M542 215 L605 175", "#26538d", "arrB", 2.3)
    c.arrow("M542 215 L562 142", "#a82e2e", "arrR", 2.3)
    c.text(612, 170, "R(mθ) q_m", 10.2, "#26538d", "start", "700", mono=True)
    c.text(568, 138, "R(nθ) k_n", 10.2, "#a82e2e", "start", "700", mono=True)
    c.card(410, 322, 266, 110, "正交旋转内积恒等式", [
        "⟨R_m q, R_n k⟩ = Re[ q⊤ R_{n-m} k ]",
        "内积仅严格依赖相对距离 (m − n)",
        "天然适用于一维序列（DNA/蛋白质/文本）",
    ], "#ecf1f8", "#26538d")

    c.zone(710, 60, 310, 395, "面板 C：无位置编码 = 集合置换等变算子", "#f5f8fc", "#c5d3e6")
    c.card(730, 108, 270, 96, "去除位置编码后的纯自注意力层", [
        "对任意行置换矩阵 Π ∈ {0,1}^{N×N}：",
        "Attn(Π X) = Π · Attn(X)",
        "打乱表格样本顺序或特征列顺序",
        "输出严格同步置换，预测分布完全不变",
    ], "#e8f5ee", "#1e6f50")
    c.arrow("M865 206 V244", "#1e6f50", "arrG", 2.1)
    c.card(730, 246, 270, 186, "为何这是表格基础模型的核心数学性质", [
        "1. 表格数据的第 i 行样本与第 j 行样本之间",
        "   没有自然语言那样的先后语序（i.i.d.可交换性）",
        "2. 列顺序把‘株高’放在第1列或第8列不应改变预测",
        "3. Set Transformer 与 TabPFN 正是利用无位置编码",
        "   自注意力精确实现贝叶斯可交换集合推断",
    ], "#ffffff", "#1e6f50")
    c.footer("图 12.1 缩放点积注意力、序列相对旋转编码（RoPE）与无位置编码集合置换等变性的统一视角")
    c.save("ch12-attention-rope-permutation-invariance.svg")


def render_ch13():
    c = Canvas(1040, 490, "Ch13 Transformer 掩码范式、FlashAttention 分块 SRAM 算子与 LoRA 低秩微调", "大模型系统工程核心机制")
    c.zone(20, 60, 325, 390, "面板 A：双向 MLM 掩码 vs 自回归因果掩码", "#f5f8fc", "#c5d3e6")
    c.text(102, 108, "双向全可见 (BERT/ESM-2)", 10.2, "#26538d", "middle", "700")
    for r in range(5):
        for col in range(5):
            c.rect(52 + col * 20, 120 + r * 20, 18, 18, "#26538d", "#ffffff", 2, 0.82)
    c.text(256, 108, "下三角因果掩码 (GPT)", 10.2, "#a82e2e", "middle", "700")
    for r in range(5):
        for col in range(5):
            vis = col <= r
            c.rect(206 + col * 20, 120 + r * 20, 18, 18, "#a82e2e" if vis else "#eef2f7", "#ffffff", 2, 0.82 if vis else 1.0)
    c.card(40, 245, 285, 182, "两类预训练目标的数学本质", [
        "1. 掩码语言建模（MLM）：随机遮盖 15% 词元，",
        "   利用双向上下文恢复 p(x_M | x_{\\M})，",
        "   最适合蛋白质结构接触与功能表征提取",
        "2. 因果语言建模（CLM）：链式法则精确分解",
        "   p(x) = ∏ p(x_t | x_{<t})，配 KV-Cache 高效生成",
    ], "#ffffff", "#26538d")

    c.zone(360, 60, 345, 390, "面板 B：FlashAttention 在线 Softmax 避免物化 L×L 矩阵", "#f9f7f2", "#dcd2be")
    c.card(382, 106, 300, 74, "GPU 显存高带宽层 HBM（容量大 40–80 GB，带宽慢）", [
        "仅存放 Q, K, V, O ∈ ℝ^{L×d}，绝不写回 N² 注意力矩阵 S, P",
    ], "#fbeeee", "#a82e2e")
    c.arrow("M485 182 V222", "#26538d", "arrB", 2.0)
    c.arrow("M575 222 V182", "#1e6f50", "arrG", 2.0)
    c.text(530, 206, "分块流式加载", 9.6, "#1a2b4c", "middle", "700")
    c.card(382, 226, 300, 118, "片上高速缓存 SRAM（约 20 MB，带宽快 10 倍以上）", [
        "分块计算 S_ij = Q_i K_j⊤ / √d",
        "维护运行最大值 m(x) 与归一化分母 l(x) 递推更新：",
        "Online Softmax 数学完全等价（零近似精度损失）",
    ], "#e8f5ee", "#1e6f50")
    c.text(532, 395, "显存复杂度从 O(L²) 严格降至线性 O(L)，吞吐提速 2–4 倍", 10.2, "#1e6f50", "middle", "700")

    c.zone(720, 60, 300, 390, "面板 C：LoRA 低秩适配器微调结构", "#f5f8fc", "#c5d3e6")
    c.card(738, 185, 118, 125, "冻结预训练权重", ["W₀ ∈ ℝ^{d×d}", "不计算优化器状态", "保留通用演化知识"], "#ecf1f8", "#6b84ab")
    c.polygon([(874, 185), (998, 185), (968, 236), (904, 236)], "#fef3e6", "#c25915", 0.9)
    c.text(936, 215, "降维 A ∈ ℝ^{r×d}", 9.8, "#8f3f0b", "middle", "700")
    c.polygon([(904, 258), (968, 258), (998, 310), (874, 310)], "#fef3e6", "#c25915", 0.9)
    c.text(936, 290, "升维 B ∈ ℝ^{d×r} (初值0)", 9.8, "#8f3f0b", "middle", "700")
    c.arrow("M936 238 V256", "#c25915", "arrO", 1.8)
    c.text(936, 250, "r ≪ d", 9.5, "#c25915", "middle", mono=True)
    c.circle(865, 362, 13, "#e8f5ee", "#1e6f50", "+")
    c.arrow("M797 312 V362 H850", "#6b84ab", "arrN", 1.8)
    c.arrow("M936 312 V362 H880", "#c25915", "arrO", 1.8)
    c.text(870, 412, "h = W₀x + (α/r) BAx（仅训 <1% 参数）", 10, "#1a2b4c", "middle", "700")
    c.footer("图 13.1 注意力可见性掩码、IO 感知 FlashAttention 分块算子与参数高效微调 LoRA")
    c.save("ch13-transformer-flashattention-lora.svg")


def render_ch14():
    c = Canvas(1040, 495, "Ch14 蛋白质语言模型 ESM-2：从无监督单序列掩码预测到三维残基接触图涌现", "Lin et al. (2023) & Bingo上游骨干")
    c.zone(20, 60, 515, 395, "面板 A：跨亿级演化序列的掩码氨基酸恢复迫使模型内化共演化耦合", "#f5f8fc", "#c5d3e6")
    aa = ["M", "G", "[MASK]", "L", "K", "…", "D", "[MASK]", "R", "V"]
    for i, a in enumerate(aa):
        m = a == "[MASK]"
        w = 54 if m else 36
        x = 38 + sum(58 if aa[k] == "[MASK]" else 40 for k in range(i))
        c.rect(x, 114, w, 32, "#fbeeee" if m else "#ffffff", "#a82e2e" if m else "#8fa8cb", 4)
        c.text(x + w / 2, 134, a, 9.8, "#a82e2e" if m else "#1a2b4c", "middle", "700", mono=True)
    c.arrow("M275 150 V184", "#26538d", "arrB", 2.1)
    c.card(52, 188, 450, 108, "ESM-2 深层 Transformer 编码器（8M → 650M → 15B 参数规模标度）", [
        "输入：单条氨基酸一级序列 s = (a₁, ..., a_L)（完全不依赖耗时多重序列比对 MSA）",
        "内部机制：RoPE 相对位置编码 + 33–48 层多头自注意力交互",
        "输出 1：逐残基上下文演化嵌入矩阵 H^(L) ∈ ℝ^{L×d}（如 ESM2-t33 为 L×1280）",
        "输出 2：各层多头注意力权重张量 A ∈ ℝ^{Layers × Heads × L × L}",
    ], "#ecf1f8", "#26538d")
    c.arrow("M275 298 V332", "#1e6f50", "arrG", 2.1)
    c.card(52, 336, 450, 96, "为什么填空任务能学会三维折叠？——进化物理学因果链", [
        "若空间折叠界面上第 i 位与第 j 位形成埋藏盐桥：要在遮盖第 i 位时准确猜回正电 Arg，",
        "注意力头必须在序列相隔百余残基处精准定位第 j 位的负电 Asp，从而自发学出三维接触图",
    ], "#e8f5ee", "#1e6f50")

    c.zone(552, 60, 468, 395, "面板 B：注意力头稀疏线性回归直接提取残基空间接触矩阵 A_contact", "#f9f7f2", "#dcd2be")
    c.text(786, 108, "对称化与 APC 背景校正后的注意力接触预测矩阵 (L × L)", 10.3, "#1a2b4c", "middle", "700")
    gx, gy, cell = 656, 126, 22
    contacts = {(1, 7), (7, 1), (2, 6), (6, 2), (3, 5), (5, 3), (2, 9), (9, 2), (4, 8), (8, 4)}
    for r in range(10):
        for col in range(10):
            if r == col:
                fill = "#1a2b4c"
            elif abs(r - col) == 1:
                fill = "#9fb8de"
            elif (r, col) in contacts:
                fill = "#a82e2e"
            else:
                fill = "#f3f6fa"
            c.rect(gx + col * cell, gy + r * cell, cell - 1.5, cell - 1.5, fill, "none", 2)
    c.text(766, 372, "对角线：一级序列骨架相邻；红格：反平行 β-折叠与远端空间接触对 (C_β < 8 Å)", 9.9, "#a82e2e", "middle", "700")
    c.text(766, 396, "下游双路供给 Bingo：节点特征 X = H^(L) + 图邻接边 E = 接触图阈值化边集", 10.1, "#26538d", "middle", "700")
    c.text(766, 422, "对孤儿基因、效应子与非模式线虫蛋白无需同源模板即可秒级生成结构感知特征", 9.7, "#516075", "middle")
    c.footer("图 14.1 ESM-2 掩码蛋白质语言模型的共演化注意力内化机制与接触图涌现原理")
    c.save("ch14-esm2-mlm-contact-emergence.svg")


def render_ch15():
    c = Canvas(1040, 485, "Ch15 图卷积（GCN）对称度归一化消息聚合、1-WL 同构表达上界与深层过平滑", "图神经网络谱与空间基础")
    c.zone(20, 60, 495, 385, "面板 A：Kipf & Welling 对称归一化邻域聚合 H^(l+1) = σ(D̃^{-1/2} Ã D̃^{-1/2} H^(l) W^(l))", "#f5f8fc", "#c5d3e6")
    nbrs = [(92, 145, "u₁ (d=2)"), (92, 248, "u₂ (d=90 枢纽)"), (92, 350, "u₃ (d=3)")]
    c.circle(275, 248, 28, "#fbeeee", "#a82e2e", "中心 v")
    for nx, ny, lbl in nbrs:
        c.circle(nx, ny, 20, "#ecf1f8", "#26538d")
        c.text(nx, ny + 35, lbl, 9.6, "#1a2b4c", "middle", "700")
        c.arrow(f"M{nx + 22} {ny} L{246} {248 + (ny - 248) * 0.25:.1f}", "#26538d", "arrB", 1.9)
    c.text(182, 180, "1 / √(d̃_v d̃_u₁)", 9.6, "#1e6f50", "middle", "700", mono=True)
    c.text(182, 236, "权重压低防度爆炸", 9.5, "#a82e2e", "middle", "700")
    c.card(332, 128, 166, 246, "三种经典图算子对比", [
        "1. GCN：固定度权平均，",
        "   一阶拉普拉斯低通滤波",
        "2. GraphSAGE：归纳式",
        "   邻居采样 + 拼接投影，",
        "   保留中心节点自身特征",
        "3. GIN：h' = MLP((1+ε)h",
        "   + ∑ h_u)，单射多重集",
        "   达到 1-WL 表达力上界",
    ], "#ffffff", "#26538d")

    c.zone(532, 60, 488, 385, "面板 B：图卷积堆叠过深引发狄利克雷能量衰减与过平滑（Over-Smoothing）", "#f9f7f2", "#dcd2be")
    c.axes(590, 392, 390, 280, "GNN 堆叠层数 L  [1 → 32 层]", "节点表征可分性 / 狄利克雷能量 E(H)")
    gcn_curve = [(596 + i * 12, 145 + 235 * (1 - math.exp(-i / 5.5))) for i in range(32)]
    res_curve = [(596 + i * 12, 145 + 48 * (1 - math.exp(-i / 8.0))) for i in range(32)]
    c.polyline(gcn_curve, "#a82e2e", 2.8)
    c.polyline(res_curve, "#1e6f50", 2.6, "6,4")
    c.text(795, 162, "绿虚线：残差跳跃连接（JK-Net / GCNII）+ PairNorm 保高频差异", 10, "#1e6f50", "middle", "700")
    c.text(805, 342, "红实线：纯GCN反复执行低通平滑，4–6层后同一连通分量节点趋同", 10, "#a82e2e", "middle", "700")
    c.text(785, 424, "蛋白接触图/PPI网络设计准则：纯GNN层通常控制在 2–4 层以内，并必须拼接初始残基嵌入", 9.7, "#516075", "middle")
    c.footer("图 15.1 对称度归一化抑制枢纽节点（Hub）主导效应及深层图网络过平滑物理机制")
    c.save("ch15-gcn-wl-oversmoothing.svg")


def render_ch16():
    c = Canvas(1040, 490, "Ch16 静态图注意力（GAT）vs 动态图注意力（GATv2）与三维 SE(3) 几何等变消息传递", "各向异性边权重与三维几何对称")
    c.zone(20, 60, 505, 390, "面板 A：为何 GATv2 交换线性投影与 LeakyReLU 顺序能消除静态排序退化", "#f5f8fc", "#c5d3e6")
    c.card(42, 106, 222, 152, "原始 GAT（静态注意力瓶颈）", [
        "e_ij = a⊤ LeakyReLU( W h_i ∥ W h_j )",
        "= LeakyReLU( a_l⊤ W h_i + a_r⊤ W h_j )",
        "缺陷：无论查询节点 i 是谁，它对",
        "所有邻居 j 的注意力打分高低排序",
        "恒定相同（退化为全局静态关注）",
    ], "#fbeeee", "#a82e2e")
    c.card(282, 106, 224, 152, "改进 GATv2（真正动态注意力）", [
        "e_ij = a⊤ LeakyReLU( W [h_i ∥ h_j] )",
        "先将 h_i 与 h_j 联合线性组合，再过",
        "非线性激活，最后与向量 a 内积",
        "优势：不同查询残基 i 可聚焦完全",
        "不同的关键催化或变构接触邻居 j",
    ], "#e8f5ee", "#1e6f50")
    c.card(42, 278, 464, 148, "多头图注意力邻域稀疏软选择更新方程", [
        "α_ij^(k) = exp(e_ij^(k)) / ∑_{u ∈ N(i)∪{i}} exp(e_iu^(k))    （仅在真实图拓扑边集上归一化）",
        "h_i' = ∥_{k=1..K} σ( ∑_{j ∈ N(i)∪{i}} α_ij^(k) W^(k) h_j )    （中间层多头拼接，末层多头平均）",
        "相比 GCN 的固定度权 1/√(d_i d_j)，GAT 允许模型自动屏蔽接触图中的假阳性噪声边",
    ], "#ffffff", "#26538d")

    c.zone(542, 60, 478, 390, "面板 B：三维分子/蛋白质图上的 E(n) / SE(3) 等变消息传递（EGNN）", "#f9f7f2", "#dcd2be")
    c.circle(650, 210, 22, "#ecf1f8", "#26538d", "i")
    c.circle(855, 165, 22, "#fef3e6", "#c25915", "j")
    c.circle(815, 295, 22, "#e8f5ee", "#1e6f50", "k")
    c.line(672, 205, 833, 170, "#26538d", 2.2)
    c.line(668, 222, 795, 285, "#1e6f50", 2.2)
    c.line(848, 186, 822, 274, "#8fa8cb", 1.5, "4,3")
    c.text(750, 172, "不变标量距离 ‖x_i − x_j‖²", 10, "#26538d", "middle", "700")
    c.arrow("M650 210 L715 196", "#a82e2e", "arrR", 2.4)
    c.text(712, 222, "等变相对位移矢量 (x_i − x_j)", 9.8, "#a82e2e", "start", "700")
    c.card(566, 336, 430, 92, "几何对称性铁律：整体刚体旋转 R 与平移 t 不改变物理能量", [
        "标量节点特征不变：h_i' = φ_h(h_i, ∑ m_ij),  其中 m_ij = φ_e(h_i, h_j, ‖x_i − x_j‖²)",
        "三维坐标更新等变：x_i' = x_i + ∑ (x_i − x_j) · φ_x(m_ij)  ⇒  Rx_i' + t 严格协变",
    ], "#ffffff", "#1e6f50")
    c.footer("图 16.1 GATv2 动态边注意力与三维欧氏群等变图网络（蛋白质口袋与配体建模基石）")
    c.save("ch16-gatv2-mpnn-equivariant-gnn.svg")


def render_ch17():
    c = Canvas(1040, 525, "Ch17 Bingo 跨物种必需基因预测架构全拆解：ESM-2 + 接触图 GAT + 嵌入域对抗训练", "Ma, Song & Gasser et al. (2024)")
    c.zone(18, 58, 1004, 244, "主流水线：仅凭蛋白质一级氨基酸序列实现无 PPI 网络依赖的必需基因端到端判别", "#f5f8fc", "#c5d3e6")
    stages = [
        (34, 96, 172, 118, "1. 一级蛋白序列输入", ["非模式生物/线虫/害虫", "无需实验PPI互作组", "无需GO注释与表达谱", "s = (a₁, a₂, ..., a_L)"], "#ffffff", "#6b84ab"),
        (228, 96, 192, 118, "2. 预训练 ESM-2 骨干", ["输出1: 残基表征 X ∈ ℝ^{L×d}", "输出2: 预测残基接触图 A", "内化十亿序列进化保守性", "与三维局部折叠拓扑"], "#ecf1f8", "#26538d"),
        (442, 96, 196, 118, "3. 多头图注意力网络 GAT", ["节点=残基，边=空间接触对", "α_ij 动态聚焦催化/活性口袋", "优于纯BiLSTM/CNN/GCN基线", "图级全局池化 z ∈ ℝ^{d_g}"], "#f3ecf9", "#6a2c91"),
        (660, 96, 176, 118, "4. 嵌入空间对抗训练", ["注入最坏扰动 δ*: ‖δ‖≤ε", "min_θ max_δ L(f_θ(X+δ), y)", "平滑物种特异序列背景噪声", "防止过拟合模式物种偏倚"], "#fbeeee", "#a82e2e"),
        (858, 96, 148, 118, "5. 概率输出与解释", ["必需基因概率 p(Ess|s)", "PR-AUC 不平衡评估", "GNNExplainer 定位致死", "关键结构域与基序"], "#e8f5ee", "#1e6f50"),
    ]
    for x, y, w, h, t, s, fl, st in stages:
        c.card(x, y, w, h, t, s, fl, st)
    for x in [206, 420, 638, 836]:
        c.arrow(f"M{x} 155 H{x + 20}", "#1a2b4c", "arrN", 2.1)

    c.zone(34, 226, 972, 62, "", "#ffffff", "#cfdbe8")
    c.text(520, 250, "对抗正则梯度回路：前向计算损失 L → 对连续嵌入 X 求反向梯度 g = ∇_X L → 构造 δ = ε·g / ‖g‖₂ → 二次前向回传累加梯度更新 θ", 10.2, "#a82e2e", "middle", "700")
    c.text(520, 272, "解决核心痛点：氨基酸是离散符号无法直接加微扰，故在 ESM-2 连续嵌入层施加 FGSM/PGD 最坏方向球约束扰动", 9.8, "#516075", "middle")

    c.zone(18, 316, 1004, 172, "下游零样本跨物种迁移（Zero-Shot Transfer）与农业/寄生线虫靶点发现闭环", "#f9f7f2", "#dcd2be")
    c.card(38, 352, 275, 118, "源域训练物种（功能基因组完备）", [
        "秀丽隐杆线虫 (C. elegans RNAi致死库)",
        "黑腹果蝇 (D. melanogaster) / 小鼠 / 人类细胞系",
        "正负样本比约 1:5 至 1:10（加权交叉熵）",
    ], "#ecf1f8", "#26538d")
    c.arrow("M318 410 H392", "#1e6f50", "arrG", 2.8)
    c.text(355, 396, "零样本迁移", 10.2, "#1e6f50", "middle", "700")
    c.card(396, 352, 295, 118, "目标域非模式生物（仅需基因组预测蛋白集）", [
        "植物寄生根结线虫 (Meloidogyne) / 捻转血矛线虫",
        "植食性农业害虫与难培养植物病原真核微生物",
        "筛选高分必需基因且排除宿主植物/益虫同源序列",
    ], "#e8f5ee", "#1e6f50")
    c.arrow("M696 410 H748", "#c25915", "arrO", 2.4)
    c.card(752, 352, 250, 118, "湿实验 HIGS / SIGS 验证闭环", [
        "设计特异性 dsRNA 喷施或宿主表达",
        "关联《植物分子生物学》Ch10 跨界RNAi",
        "关联《植物免疫学》Ch12 线虫昆虫防控",
    ], "#fef3e6", "#c25915")
    c.footer("图 17.1 Bingo 工作流完整架构拆解：融合蛋白质大语言模型、图注意力与对抗训练实现跨物种必需基因挖掘")
    c.save("ch17-bingo-esm2-gat-adversarial.svg")


def render_ch18():
    c = Canvas(1040, 500, "Ch18 先验数据拟合网络（PFN）：离线合成先验预训练与单次前向摊销贝叶斯推理", "Müller et al. (2022) 核心定理")
    c.zone(20, 60, 505, 400, "面板 A：两阶段范式转换——将耗时的逐数据集拟合摊销为一次前向传播", "#f5f8fc", "#c5d3e6")
    c.card(42, 102, 460, 122, "阶段一（仅离线执行一次）：在先验合成宇宙上最小化期望交叉熵", [
        "1. 从结构因果模型与高斯过程先验 p(D) 采样上亿个小表格 D = D_train ∪ {(x_test, y_test)}",
        "2. 遮住 y_test，将整个训练集 (X_train, y_train) 与查询样本 x_test 作为上下文词元输入",
        "3. 优化损失 L_PFN(θ) = E_{D ∼ p(D)} [ −log q_θ(y_test | x_test, D_train) ]",
        "4. 定理证明：全局最优解 q_θ* 严格收敛于真实贝叶斯后验预测分布 p(y | x, D_train)",
    ], "#ecf1f8", "#26538d")
    c.arrow("M272 226 V268", "#1e6f50", "arrG", 2.4)
    c.text(355, 252, "冻结全部网络权重 θ*（推理零梯度更新）", 10.2, "#1e6f50", "start", "700")
    c.card(42, 272, 460, 162, "阶段二（在线面对全新真实用户数据集）：秒级上下文学习（ICL）", [
        "输入：你的真实实验小表格 D_real = {(x₁,y₁), ..., (x_N,y_N)} + 待预测样本 x_query",
        "无需网格搜索超参、无需交叉验证调树深、无需反向传播跑 Epoch",
        "单次 GPU 前向传播（< 1 秒）直接输出校准分类概率或连续分布密度",
        "本质对比：传统ML用优化器在参数空间找解；PFN用注意力在激活空间执行贝叶斯积分",
    ], "#e8f5ee", "#1e6f50")

    c.zone(542, 60, 478, 400, "面板 B：Riemann 分段常数条形分布头（Bar Distribution）建模任意多峰连续回归", "#f9f7f2", "#dcd2be")
    c.axes(596, 392, 392, 265, "目标连续变量 y（按先验分位数切分为 B 个非等宽区间桶）", "预测概率密度 q_θ(y | x, D)")
    widths = [28, 24, 20, 18, 16, 16, 18, 20, 22, 22, 20, 18, 18, 22, 26, 32]
    heights = [18, 42, 95, 168, 210, 175, 102, 52, 34, 48, 92, 138, 115, 64, 28, 12]
    cur_x = 606
    for bw, bh in zip(widths, heights):
        c.rect(cur_x, 392 - bh, bw - 2, bh, "#26538d", "#1a2b4c", 2, 0.8)
        cur_x += bw
    c.text(792, 118, "突破高斯单峰 MSE 假设：Softmax 输出 B 个桶概率，原生表达偏态、重尾与双峰后验", 10, "#1a2b4c", "middle", "700")
    c.text(792, 434, "可同时解析读出后验均值 E[y]、中位数、任意分位数与保形置信区间", 10, "#1e6f50", "middle", "700")
    c.footer("图 18.1 先验数据拟合网络（PFN）摊销贝叶斯推断定理与分段常数回归分布输出头")
    c.save("ch18-pfn-amortized-bayesian-bar-dist.svg")


def render_ch19():
    c = Canvas(1040, 535, "Ch19 TabPFN v1 到 v2 核心架构跃迁：二维单元格交替注意力、随机属性词元与防泄漏掩码", "Hollmann & Hutter et al. (Nature 2025)")
    c.zone(18, 58, 312, 435, "面板 A：TabPFN v1 的单行词元压缩瓶颈", "#fbeeee", "#e0b4b4")
    for r in range(5):
        is_test = r >= 3
        c.rect(42, 108 + r * 34, 264, 26, "#ffffff" if not is_test else "#fef3e6", "#a82e2e" if not is_test else "#c25915", 4)
        lbl = f"训练样本行 {r+1}: 整行压成 1 个向量" if not is_test else f"测试样本行 {r-2}: [x_test, 零填充 y]"
        c.text(174, 125 + r * 34, lbl, 9.8, "#1a2b4c", "middle")
    c.card(42, 294, 264, 178, "v1 架构局限（ICLR 2023）", [
        "1. 整行 p 个异质特征被单层线性投影",
        "   硬塞进单一词元向量，列间细粒度",
        "   非线性交互损失严重",
        "2. 特征数上限紧（≤100列），缺失值与",
        "   高基数类别变量需外部预处理",
        "3. 仅支持小规模分类（N ≤ 1,000）",
    ], "#ffffff", "#a82e2e")

    c.zone(344, 58, 372, 435, "面板 B：TabPFN v2 二维单元格网格与行列交替注意力", "#f5f8fc", "#c5d3e6")
    c.text(530, 104, "表格视为 2D 单元格张量 E ∈ ℝ^{(N_tr+N_te) × (p+1) × d}", 10.3, "#1a2b4c", "middle", "700")
    gx, gy = 382, 120
    cols = ["特征 1", "特征 2", "特征 p", "目标 y"]
    for ci, cname in enumerate(cols):
        c.text(gx + 34 + ci * 74, gy - 4, cname, 9.5, "#26538d", "middle", "700")
    for r in range(5):
        is_te = r >= 3
        c.text(gx - 8, gy + 18 + r * 34, f"Tr{r+1}" if not is_te else f"Te{r-2}", 9.5, "#1a2b4c", "end", "700")
        for ci in range(4):
            is_target_mask = is_te and ci == 3
            fill = "#fbeeee" if is_target_mask else ("#e8f5ee" if ci == 3 else "#ecf1f8")
            stroke = "#a82e2e" if is_target_mask else "#26538d"
            c.rect(gx + ci * 74, gy + r * 34, 66, 26, fill, stroke, 4)
            txt = "? 待预测" if is_target_mask else (f"y_{r+1}" if ci == 3 else f"c_{r+1,{ci+1}}")
            c.text(gx + 33 + ci * 74, gy + 17 + r * 34, txt, 9.3, "#a82e2e" if is_target_mask else "#1a2b4c", "middle", mono=not is_target_mask)
    c.arrow("M392 302 H662", "#6a2c91", "arrP", 2.2)
    c.text(530, 318, "① 列向自注意力（跨特征交互：同一行内各列特征与标签彼此聚合）", 9.8, "#6a2c91", "middle", "700")
    c.arrow("M366 135 V268", "#1e6f50", "arrG", 2.2)
    c.card(364, 334, 332, 140, "v2 两大关键创新设计", [
        "② 行向自注意力（跨样本ICL：同列内测试样本检索相似训练样本）",
        "③ 随机属性词元化（Randomized Feature Tokenization）：",
        "   为每列叠加随机正交标识向量 p_j ∼ N(0,I)，既防止完全相同数值",
        "   的不同列不可区分，又在期望意义上严格保持列置换不变性",
        "④ 训练集 KV 缓存：一次编码训练集，批量毫秒级查询海量测试点",
    ], "#ffffff", "#26538d")

    c.zone(730, 58, 292, 435, "面板 C：严格防测试泄漏的行注意力掩码", "#f9f7f2", "#dcd2be")
    c.text(876, 106, "行向注意力可见性矩阵 (Key 列 ← Query 行)", 9.8, "#1a2b4c", "middle", "700")
    mx, my, ms = 786, 126, 32
    labels = ["Tr₁", "Tr₂", "Tr₃", "Te₁", "Te₂"]
    for i, lb in enumerate(labels):
        c.text(mx - 8, my + 20 + i * ms, lb, 9.5, "#1a2b4c", "end", "700")
        c.text(mx + 15 + i * ms, my - 5, lb, 9.5, "#1a2b4c", "middle", "700")
    for r in range(5):
        for col in range(5):
            allowed = col < 3
            fill = "#1e6f50" if (r < 3 and col < 3) else ("#26538d" if (r >= 3 and col < 3) else "#eef2f7")
            c.rect(mx + col * ms, my + r * ms, ms - 2, ms - 2, fill, "#ffffff", 3, 0.88 if allowed else 1.0)
            c.text(mx + 15 + col * ms, my + 20 + r * ms, "✓" if allowed else "✕", 10.5, "#ffffff" if allowed else "#a82e2e", "middle", "700")
    c.card(746, 304, 260, 170, "单向二分图掩码的两条铁律", [
        "1. 训练行 ↔ 训练行（绿✓）：全双向互看，",
        "   协同估计特征分布、缺失模式与噪声水平",
        "2. 测试行 → 训练行（蓝✓）：只读检索训练证据",
        "3. 严禁任何行关注测试行（✕）：",
        "   一则彻底阻断测试集分布泄漏（Transductive",
        "   Leakage），二则保证预测单点与预测一万点",
        "   给出逐位完全一致的概率输出",
    ], "#ffffff", "#1e6f50")
    c.footer("图 19.1 TabPFN v2 二维单元格交替注意力、随机属性词元与严格防测试泄漏掩码矩阵")
    c.save("ch19-tabpfn-v2-2d-alternating-attention.svg")


def render_ch20():
    c = Canvas(1040, 485, "Ch20 去噪分数匹配扩散模型（DDPM / SDE）与最优传输条件流匹配（Flow Matching）", "现代连续空间生成范式")
    c.zone(20, 60, 515, 385, "面板 A：前向高斯加噪破坏结构与反向分数场 ∇_x log p_t(x) 逐步去噪折叠", "#f5f8fc", "#c5d3e6")
    c.card(44, 118, 128, 92, "真实结构分布 x₀", ["天然蛋白质三维坐标", "或全原子配体构象", "x₀ ∼ p_data(x)"], "#e8f5ee", "#1e6f50")
    c.card(214, 118, 128, 92, "中间含噪态 x_t", ["x_t = √ᾱ_t x₀ + √(1−ᾱ_t) ε", "结构轮廓部分模糊", "t ∈ (0, T)"], "#ecf1f8", "#26538d")
    c.card(384, 118, 128, 92, "各向同性白噪声 x_T", ["x_T ∼ N(0, I)", "彻底抹除几何信息", "可平凡采样起点"], "#fbeeee", "#a82e2e")
    c.arrow("M174 148 H212", "#a82e2e", "arrR", 2.0)
    c.arrow("M344 148 H382", "#a82e2e", "arrR", 2.0)
    c.text(278, 106, "前向扩散过程 q(x_t | x₀)（固定解析高斯核，无学习参数）", 10, "#a82e2e", "middle", "700")
    c.arrow("M382 184 H344", "#1e6f50", "arrG", 2.4)
    c.arrow("M212 184 H174", "#1e6f50", "arrG", 2.4)
    c.card(44, 246, 468, 172, "反向生成 SDE / 概率流 ODE 与去噪神经网络 ε_θ(x_t, t)", [
        "核心等价性：得分函数 ∇_{x_t} log p_t(x_t) = − ε_θ(x_t, t) / √(1 − ᾱ_t)",
        "神经网络只需在任意噪声尺度 t 下预测所加高斯噪声 ε（或直接预测干净坐标 x̂₀）",
        "直观物理图像：在对数概率密度景观上沿梯度方向把随机散落的原子云推回低自由能流形",
    ], "#ffffff", "#26538d")

    c.zone(552, 60, 468, 385, "面板 B：扩散弯曲随机轨迹 vs 条件流匹配（CFM）直线速度场积分", "#f9f7f2", "#dcd2be")
    c.circle(608, 252, 16, "#fbeeee", "#a82e2e", "x₁")
    c.text(608, 286, "噪声先验 N(0,I)", 9.6, "#a82e2e", "middle", "700")
    c.circle(945, 175, 16, "#e8f5ee", "#1e6f50", "x₀")
    c.circle(945, 330, 16, "#e8f5ee", "#1e6f50", "x₀'")
    diff_path = [(624, 246), (675, 195), (725, 222), (780, 155), (842, 192), (927, 176)]
    c.polyline(diff_path, "#a82e2e", 2.2, "5,3")
    c.arrow("M624 256 L927 326", "#26538d", "arrB", 2.8)
    c.text(780, 138, "传统扩散SDE：弯曲轨迹需百步离散积分", 10, "#a82e2e", "middle", "700")
    c.text(775, 318, "条件流匹配 x_t = (1−t)x₀ + t x₁：目标速度场恒为直线 (x₁−x₀)", 10, "#26538d", "middle", "700")
    c.text(786, 405, "仅需 10–20 步常微分方程（ODE）欧拉积分即可高保真生成分子构象（FrameFlow / AlphaFold3）", 9.8, "#516075", "middle")
    c.footer("图 20.1 扩散概率模型分数匹配原理与直线最优传输条件流匹配（CFM）加速机制")
    c.save("ch20-vae-diffusion-flow-matching.svg")


def render_ch21():
    c = Canvas(1040, 510, "Ch21 AlphaFold3 核心架构：Pairformer 三角乘法几何约束、全原子扩散与 PAE 置信矩阵", "Abramson et al. (Nature 2024)")
    c.zone(20, 60, 545, 410, "面板 A：精简 MSA 负担的 Pairformer 主干 + 跨模态全原子直接坐标扩散模块", "#f5f8fc", "#c5d3e6")
    c.card(40, 102, 162, 104, "多模态统一词元输入", ["蛋白质氨基酸残基", "DNA / RNA 核苷酸", "小分子配体/金属离子", "共价糖基化/尿苷酸化PTM"], "#ecf1f8", "#26538d")
    c.arrow("M204 154 H232", "#26538d", "arrB", 2)
    c.card(234, 102, 156, 104, "48层 Pairformer 主干", ["大幅削减4层轻量MSA", "聚焦单一序列 s_i 与", "残基对表征 z_ij ∈ ℝ^{L×L×d}", "三角乘法更新 + 三角注意力"], "#f3ecf9", "#6a2c91")
    c.arrow("M392 154 H420", "#6a2c91", "arrP", 2)
    c.card(422, 102, 124, 104, "全原子扩散模块", ["废除AF2刚体扭转角框", "直接在三维笛卡尔空间", "对全部重原子去噪生成", "多尺度Transformer去噪"], "#e8f5ee", "#1e6f50")

    c.zone(40, 224, 506, 226, "三维欧氏空间三角不等式在 Pair Representation z_ij 上的代数强制实现", "#ffffff", "#cfdbe8")
    c.circle(115, 295, 19, "#ecf1f8", "#26538d", "i")
    c.circle(255, 295, 19, "#ecf1f8", "#26538d", "j")
    c.circle(185, 405, 19, "#fef3e6", "#c25915", "k")
    c.arrow("M135 295 H234", "#a82e2e", "arrR", 2.4)
    c.line(126, 312, 174, 388, "#26538d", 2.0, "5,3")
    c.line(244, 312, 196, 388, "#26538d", 2.0, "5,3")
    c.text(185, 284, "待更新边 z_ij", 10, "#a82e2e", "middle", "700")
    c.text(392, 292, "z_ij ← z_ij + ∑_k g_ij ⊙ (a_ik ⊙ b_jk)", 10.2, "#1a2b4c", "middle", "700", mono=True)
    c.text(392, 320, "物理含义：若残基 i 靠近中介点 k，且 j 也靠近 k，", 9.8, "#36465e", "middle")
    c.text(392, 340, "则三维空间中 i 与 j 的距离必受三角不等式约束：", 9.8, "#36465e", "middle")
    c.text(392, 362, "|d_ik − d_jk| ≤ d_ij ≤ d_ik + d_jk", 10.2, "#26538d", "middle", "700", mono=True)
    c.text(392, 392, "消除二维接触矩阵向三维坐标嵌入时的几何自相矛盾", 9.8, "#1e6f50", "middle", "700")

    c.zone(582, 60, 438, 410, "面板 B：预期对齐误差（PAE）矩阵判读刚性互作 vs 虚假贴附", "#f9f7f2", "#dcd2be")
    c.text(695, 108, "真实效应子-靶标复合物", 10.2, "#1e6f50", "middle", "700")
    c.rect(615, 122, 78, 78, "#1e6f50", "#ffffff", 2, 0.88)
    c.rect(695, 122, 78, 78, "#2e8562", "#ffffff", 2, 0.78)
    c.rect(615, 202, 78, 78, "#2e8562", "#ffffff", 2, 0.78)
    c.rect(695, 202, 78, 78, "#1e6f50", "#ffffff", 2, 0.88)
    c.text(695, 300, "跨链非对角块深绿(PAE<5Å)", 9.6, "#1e6f50", "middle", "700")
    c.text(695, 317, "ipTM > 0.75：刚性锁定界面", 9.5, "#1e6f50", "middle")

    c.text(905, 108, "各自独立折叠但无互作", 10.2, "#a82e2e", "middle", "700")
    c.rect(825, 122, 78, 78, "#1e6f50", "#ffffff", 2, 0.88)
    c.rect(905, 122, 78, 78, "#eef2f6", "#cbd6e6", 2)
    c.rect(825, 202, 78, 78, "#eef2f6", "#cbd6e6", 2)
    c.rect(905, 202, 78, 78, "#1e6f50", "#ffffff", 2, 0.88)
    c.text(905, 300, "非对角块苍白(PAE>25Å)", 9.6, "#a82e2e", "middle", "700")
    c.text(905, 317, "ipTM < 0.4：相对取向随机", 9.5, "#a82e2e", "middle")

    c.card(602, 340, 398, 112, "AlphaFold3 扩散生成的特有伪影警示（幻觉螺旋）", [
        "由于扩散生成模型倾向输出高似然局部规整结构，AF3 在天然固有无序区（IDR）",
        "偶尔会‘幻觉’出虚假的长直 α-螺旋（Spurious Hallucinated Helices），但对应",
        "残基的 pLDDT 极低（<50）且跨区 PAE 极高；严禁不看 PAE/ipTM 仅截彩图下结论",
    ], "#fbeeee", "#a82e2e")
    c.footer("图 21.1 AlphaFold3 Pairformer + 全原子扩散架构与跨链复合物 PAE 矩阵质控铁律")
    c.save("ch21-alphafold3-pairformer-diffusion.svg")


def render_ch22():
    c = Canvas(1040, 485, "Ch22 可解释人工智能（XAI）：合作博弈论 Shapley 值与 GNNExplainer 互信息子图掩码", "从黑箱预测到可检验生物学机制")
    c.zone(20, 60, 495, 385, "面板 A：SHAP 可加特征归因 f(x) = φ₀ + ∑_{j=1..p} φ_j（满足局部保真、缺失与对称公理）", "#f5f8fc", "#c5d3e6")
    c.line(82, 130, 82, 385, "#6b84ab", 1.5, "4,4")
    c.text(82, 115, "基线期望 E[f(X)] = 0.18", 9.8, "#516075", "middle", "700")
    bars = [
        (82, 152, 145, "+0.34  保守催化域P-loop完整", "#1e6f50"),
        (227, 200, 108, "+0.25  ESM-2进化保守熵极低", "#1e6f50"),
        (275, 248, 60, "−0.14  存在高同源旁系拷贝补偿", "#a82e2e"),
        (275, 296, 86, "+0.20  单拷贝管家转录接触中心", "#1e6f50"),
    ]
    for bx, by, bw, lbl, col in bars:
        c.rect(bx, by, bw, 28, col, "none", 4, 0.85)
        c.text(bx + bw + 10 if col == "#1e6f50" else bx - 10, by + 18, lbl, 9.8, col, "start" if col == "#1e6f50" else "end", "700")
    c.line(361, 130, 361, 385, "#1a2b4c", 2.0)
    c.text(361, 408, "单样本最终预测概率 f(x) = 0.83（高置信必需基因候选）", 10.2, "#1a2b4c", "middle", "700")

    c.zone(532, 60, 488, 385, "面板 B：GNNExplainer 最大化预测与子图互信息 max_M I(Y, (G_S, X_S))", "#f9f7f2", "#dcd2be")
    pts = [(615, 165), (695, 135), (665, 240), (775, 185), (765, 285), (875, 155), (890, 265), (945, 205)]
    weak_edges = [(0, 1), (0, 2), (1, 3), (4, 6), (5, 7), (6, 7)]
    strong_edges = [(1, 2), (2, 3), (2, 4), (3, 4), (3, 5)]
    for u, v in weak_edges:
        c.line(pts[u][0], pts[u][1], pts[v][0], pts[v][1], "#cbd6e6", 1.5, "4,4")
    for u, v in strong_edges:
        c.line(pts[u][0], pts[u][1], pts[v][0], pts[v][1], "#a82e2e", 3.2)
    for idx, (px, py) in enumerate(pts):
        core = idx in (1, 2, 3, 4, 5)
        c.circle(px, py, 16 if core else 12, "#fbeeee" if core else "#ecf1f8", "#a82e2e" if core else "#8fa8cb", f"R{idx+1}")
    c.card(556, 326, 440, 102, "连续边掩码 M ∈ [0,1]^{|E|} + 熵稀疏正则优化（Bingo 致死基序定位器）", [
        "目标：min_M  − ∑_c 1[ŷ=c] log P_Φ(Y=c | G_c ⊙ σ(M), X_c) + λ₁ ‖σ(M)‖₁ + λ₂ H(σ(M))",
        "剔除对预测无贡献的 85% 外周环区接触边，仅保留维持催化口袋完整的最小充分子图",
        "警示：原始注意力权重 α_ij 不等于因果贡献度，必须配合掩码扰动或积分梯度交叉验证",
    ], "#ffffff", "#26538d")
    c.footer("图 22.1 表格/特征级 Shapley 瀑布归因图与图神经网络最小充分解释子图提取机制")
    c.save("ch22-shap-ig-gnnexplainer.svg")


def render_ch23():
    c = Canvas(1040, 495, "Ch23 科学机器学习评测铁律：序列同源数据泄漏（Homology Leakage）阻断与保形预测", "可信AI与湿实验闭环边界")
    c.zone(20, 60, 505, 395, "面板 A：随机划分导致的旁系同源记忆虚高 vs 序列聚类留出（Cluster-Split CV）", "#f5f8fc", "#c5d3e6")
    c.card(42, 106, 224, 156, "错误示范：全库随机 8:2 切分", [
        "拟南芥 NLR 家族含数十个 >70% 序列",
        "一致性的串联重复旁系同源基因：",
        "AT1G12210 分在训练集，近亲拷贝",
        "AT1G12220 分在测试集 → 模型仅靠",
        "序列死记硬背拿到虚假 AUC = 0.97",
    ], "#fbeeee", "#a82e2e")
    c.card(282, 106, 222, 156, "黄金标准：MMseqs2 <30% 聚类划分", [
        "1. 先按序列一致性 ≤30%（或结构域超家族",
        "   /物种演化支）连边构成连通同源簇",
        "2. 同一同源簇的所有蛋白强制整体进入",
        "   训练集或整体进入独立测试集",
        "3. 真实跨家族泛化 PR-AUC 方为可信指标",
    ], "#e8f5ee", "#1e6f50")
    c.card(42, 282, 462, 152, "四类高频科学数据泄漏自检清单", [
        "1. 预处理全局泄漏：在切分训练/测试集之前对全表做了标准化、缺失插补或差异基因筛选",
        "2. 同源/基因家族泄漏：跨物种迁移测试集中混入了源域训练基因的直系同源物（Orthologs）",
        "3. 时序未来穿越：在动态预测中使用全局归一化或双向 BiLSTM 读取了 t' > t 的测量值",
        "4. 批次混杂捷径：阳性样本测自批次 A、阴性测自批次 B，模型实际分类的是测序仪噪声",
    ], "#ffffff", "#26538d")

    c.zone(542, 60, 478, 395, "面板 B：无分布假设的分裂保形预测（Split Conformal Prediction）有限样本覆盖保证", "#f9f7f2", "#dcd2be")
    c.card(566, 106, 430, 128, "三步构造严格满足 P(y_test ∈ C(x_test)) ≥ 1 − α 的预测集合", [
        "1. 留出独立校准集 D_cal（n 个可交换样本），定义非符合性得分 s_i = 1 − f̂(x_i)_{y_i}",
        "2. 计算有限样本修正分位数 q̂ = Quantile( {s₁,...,s_n},  ⌈(n+1)(1−α)⌉ / n )",
        "3. 对新测试样本输出候选集 C(x_test) = { y : 1 − f̂(x_test)_y ≤ q̂ }",
    ], "#ecf1f8", "#26538d")
    c.arrow("M781 236 V268", "#1e6f50", "arrG", 2.1)
    c.card(566, 270, 206, 162, "高确定性样本 x_a", [
        "C(x_a) = { 必需基因 }",
        "集合大小 |C| = 1（精确单选）",
        "优先送入湿实验敲除/RNAi验证",
    ], "#e8f5ee", "#1e6f50")
    c.card(790, 270, 206, 162, "分布边界模糊样本 x_b", [
        "C(x_b) = { 必需, 非必需 }",
        "集合大小 |C| = 2（主动弃权预警）",
        "提示需补充结构或转录证据再决策",
    ], "#fef3e6", "#c25915")
    c.footer("图 23.1 阻断生物序列同源泄漏的聚类交叉验证与有限样本严格覆盖的保形预测框架")
    c.save("ch23-homology-leakage-conformal-prediction.svg")


def render_toolkit():
    c = Canvas(1040, 490, "AI架构工具箱：面向科学研究的数据模态、样本规模与计算约束选型总决策树", "Toolkit 案头实战速查")
    c.card(380, 68, 280, 50, "第一步：审视核心数据几何模态与样本量 N", ["切忌未看数据先定复杂大模型"], "#1a2b4c", "#1a2b4c", "#ffffff", "#d0ddf0")
    branches = [
        (30, 168, 232, 138, "异质表格 (Tabular: 行×列)", [
            "• N ≤ 10,000, p ≤ 500：",
            "  首选 TabPFN v2（零调参ICL）",
            "• N > 10,000 或超宽特征：",
            "  LightGBM / CatBoost + SHAP",
            "• p ≫ N 组学：ElasticNet + PFN",
        ], "#ecf1f8", "#26538d"),
        (280, 168, 232, 138, "一维序列 (DNA / RNA / 蛋白)", [
            "• 已知数据富集局部基序：",
            "  空洞残差 1D-CNN / BiLSTM",
            "• 蛋白质功能/进化迁移：",
            "  冻结/LoRA 微调 ESM-2",
            "• 超长基因组(>100kb)：Mamba",
        ], "#e8f5ee", "#1e6f50"),
        (530, 168, 232, 138, "时序动态 (Time-Series)", [
            "• 稀疏非均匀含噪组学轨迹",
            "  且求因果调控边(N_t ≤ 30)：",
            "  首选 BINGO (GP-SDE + MCMC)",
            "• 密集长程传感器表型流：",
            "  单向 LSTM / PatchTST / SSM",
        ], "#fef3e6", "#c25915"),
        (780, 168, 230, 138, "拓扑图与三维结构 (Graph/3D)", [
            "• 序列衍生蛋白接触图分类：",
            "  Bingo 范式 (ESM-2 + GATv2)",
            "• 分子属性/口袋：SE(3)/EGNN",
            "• 复合物三维全原子建模：",
            "  AlphaFold3 (必查ipTM+PAE)",
        ], "#f3ecf9", "#6a2c91"),
    ]
    for x, y, w, h, t, s, fl, st in branches:
        c.arrow(f"M520 118 V144 H{x + w / 2:.0f} V166", "#1a2b4c", "arrN", 1.8)
        c.card(x, y, w, h, t, s, fl, st)

    c.zone(30, 330, 980, 126, "第二步：所有架构上线湿实验前必须通过的三道质量红线门控", "#fbeeee", "#e0b4b4")
    gates = [
        (52, 364, 296, 76, "门控 1：严苛无泄漏划分", ["蛋白按 MMseqs2 <30% 聚类留出；时序严格按时间轴前向切分"], "#ffffff", "#a82e2e"),
        (372, 364, 296, 76, "门控 2：简单基线击败检验", ["复杂深度架构必须在相同划分下统计显著超越 Ridge 与 GBDT 基线"], "#ffffff", "#a82e2e"),
        (692, 364, 296, 76, "门控 3：不确定性与归因核验", ["检查概率校准曲线（ECE）/保形集，并用 SHAP/GNNExplainer 排查伪影特征"], "#ffffff", "#a82e2e"),
    ]
    for x, y, w, h, t, s, fl, st in gates:
        c.card(x, y, w, h, t, s, fl, st)
    c.footer("工具箱总图 · 以归纳偏置匹配数据几何，以统计严密性护航生物学发现")
    c.save("toolkit-architecture-selection-map.svg")


def render_all():
    render_overview()
    render_learning_intuition()
    render_ch00()
    render_ch01()
    render_ch02()
    render_ch03()
    render_ch04()
    render_ch05()
    render_ch06()
    render_ch07()
    render_ch08()
    render_ch09()
    render_ch10()
    render_ch11()
    render_ch12()
    render_ch13()
    render_ch14()
    render_ch15()
    render_ch16()
    render_ch17()
    render_ch18()
    render_ch19()
    render_ch20()
    render_ch21()
    render_ch22()
    render_ch23()
    render_toolkit()
    svgs = sorted(OUT.glob("*.svg"))
    print(f"Rendered and XML-validated {len(svgs)} SVG figures in {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    render_all()
