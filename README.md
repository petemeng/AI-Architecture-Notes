# 现代AI架构原理：从数理先验、门控序列与图网络到TabPFN及生物基础模型（v1.1）

面向计算机与数据科学学习者、生命科学研究生及植物免疫、功能基因组与多组学建模科研人员的中文系统教材与架构选型参考书。本书作为[《植物免疫学：从基础概念到机制与证据》](https://petemeng.github.io/Plant-Immunity-Notes/)与[《植物分子生物学：从大分子原理到免疫机制解析与分子工程》](https://petemeng.github.io/Plant-Molecular-Biology-Notes/)的同级姊妹教材，采用统一的 **8 篇 24 章（`Ch00–Ch23`）** 第一性原理架构，顶部导航栏直达 **AI架构工具箱（`Toolkit` 四部工程选型与排障手册）**、**开放许可原图溯源清单**与**矩阵求导/超参数速查附录**。全书内嵌 **61 幅开放获取（CC BY / CC BY-SA / CC0 / Public Domain）学术论文与 Wikimedia Commons 经典原图**及 **16 幅 CNS 期刊综述级架构机制图谱**（支持点击放大灯箱精读），全部采用原生 MkDocs Material Markdown 语法编写，支持在线检索阅读与单文件离线整书导出。

- **在线阅读**：[https://petemeng.github.io/AI-Architecture-Notes/](https://petemeng.github.io/AI-Architecture-Notes/)
- **阅读起点**：[前言与全书导览](docs/index.md) · [学习路线与三书联动指南](docs/learning/学习路线与三书联动指南.md) · [张量尺度、算力数量级与归纳偏置直觉](docs/learning/张量尺度算力数量级与归纳偏置直觉.md)
- **AI架构工具箱（Toolkit）**：[工具箱总览](docs/toolkit/index.md) · [模态、样本规模与归纳偏置选型手册](docs/toolkit/数据类型样本规模与归纳偏置选型决策手册.md) · [损失函数、激活归一化与位置编码速查](docs/toolkit/损失函数激活归一化与位置编码速查手册.md) · [训练崩溃诊断与消融实验速查](docs/toolkit/训练不稳定性诊断梯度流监控与消融实验设计速查.md) · [十项奠基与标杆AI架构原始论文拆解](docs/toolkit/十项奠基与标杆AI架构原始论文逻辑拆解.md)
- **附录与边界**：[核心术语表](docs/appendix/术语表.md) · [张量记号、矩阵求导恒等式与超参数速查](docs/appendix/张量记号矩阵求导恒等式与超参数量级速查.md) · [原图来源与开放许可说明](docs/appendix/原图来源与使用说明.md) · [版本说明与证据边界](docs/appendix/版本说明与证据边界.md)

---

## 全书架构（8 篇 24 章 + AI架构工具箱附册 + 原图溯源附录）

本书从矩阵微积分、贝叶斯后验预测分布与结构因果模型（SCM）出发，完整打通表格梯度提升树（XGBoost/LightGBM/CatBoost）、多层感知机与卷积残差流、循环网络梯度谱与门控循环单元（LSTM/GRU/BiLSTM）、选择性状态空间（Mamba）、**BINGO 高斯过程时序微分方程网络推断**、Transformer 与蛋白质大语言模型（ESM-2）、图谱卷积与图注意力（GCN/GIN/GATv2）、**Bingo（ESM-2 + GAT + 对抗训练）跨物种必需基因零样本预测架构**、**先验数据拟合网络（PFN）与 TabPFN v1/v2 表格基础模型**，直至 AlphaFold3 全原子扩散折叠、博弈论 SHAP / GNNExplainer 可解释归因及科学机器学习同源泄漏防控：

| 篇章 | 章节范围 | 核心内容与文件入口 |
|---|---|---|
| **第一篇：数理统计、贝叶斯先验与优化底座** | `Ch00–Ch03` | [Ch00 线性代数、矩阵分解与自动微分计算图](docs/part1-数理统计贝叶斯先验与优化底座/ch00-线性代数矩阵分解张量微积分与自动微分计算图.md)、[Ch01 概率信息论、贝叶斯后验预测与变分推断](docs/part1-数理统计贝叶斯先验与优化底座/ch01-概率信息论贝叶斯后验预测分布与变分推断基础.md)、[Ch02 经验风险、随机优化动力学与归纳偏置](docs/part1-数理统计贝叶斯先验与优化底座/ch02-经验风险随机优化动力学正则化与归纳偏置.md)、[Ch03 高斯过程核方法、结构因果模型与先验生成](docs/part1-数理统计贝叶斯先验与优化底座/ch03-高斯过程核方法结构因果模型与先验数据生成机制.md) |
| **第二篇：经典统计建模与表格梯度提升树** | `Ch04–Ch05` | [Ch04 高维线性模型、稀疏惩罚回归与核支持向量机](docs/part2-经典统计建模与表格梯度提升树/ch04-高维线性模型稀疏惩罚回归核支持向量机与降维流形.md)、[Ch05 决策树分裂、随机森林与梯度提升树架构](docs/part2-经典统计建模与表格梯度提升树/ch05-决策树分裂准则随机森林与梯度提升树架构.md) |
| **第三篇：深度表示模块、归一化残差与卷积架构** | `Ch06–Ch07` | [Ch06 多层感知机、数值特征编码、归一化与残差流](docs/part3-深度表示模块归一化残差与卷积架构/ch06-多层感知机数值特征编码归一化层与残差流.md)、[Ch07 卷积网络、空洞感受野、平移等变性与基序扫描](docs/part3-深度表示模块归一化残差与卷积架构/ch07-卷积神经网络空洞感受野平移等变性与序列基序扫描.md) |
| **第四篇：门控循环网络、状态空间与BINGO时序动力学** | `Ch08–Ch11` | [Ch08 序列状态递推、BPTT与梯度消失爆炸谱分析](docs/part4-门控循环网络状态空间与BINGO时序动力学/ch08-序列状态递推随时间反向传播与梯度消失爆炸谱分析.md)、[Ch09 恒定误差流、LSTM/GRU门控与BiLSTM架构](docs/part4-门控循环网络状态空间与BINGO时序动力学/ch09-恒定误差旋转木马LSTM与GRU门控机制及BiLSTM架构.md)、[Ch10 连续隐状态、结构化状态空间与选择性Mamba](docs/part4-门控循环网络状态空间与BINGO时序动力学/ch10-连续时间隐状态结构化状态空间模型与选择性Mamba架构.md)、[Ch11 随机微分方程与BINGO高斯过程时序网络推断](docs/part4-门控循环网络状态空间与BINGO时序动力学/ch11-非线性随机微分方程与BINGO高斯过程动力学网络推断.md) |
| **第五篇：注意力机制、Transformer与蛋白质语言模型** | `Ch12–Ch14` | [Ch12 缩放点积注意力、RoPE位置编码与集合置换不变性](docs/part5-注意力机制Transformer与蛋白质语言模型/ch12-缩放点积注意力多头子空间位置编码与集合置换不变性.md)、[Ch13 Transformer编解码器、预训练范式与硬件感知算子](docs/part5-注意力机制Transformer与蛋白质语言模型/ch13-Transformer编解码器预训练范式硬件感知注意力与微调.md)、[Ch14 蛋白质与基因组语言模型：ESM-2与接触涌现](docs/part5-注意力机制Transformer与蛋白质语言模型/ch14-蛋白质与基因组语言模型ESM2掩码演化表征与接触涌现.md) |
| **第六篇：图神经网络与Bingo跨物种必需基因架构** | `Ch15–Ch17` | [Ch15 图拉普拉斯谱理论、GCN、GIN表达力与过平滑](docs/part6-图神经网络与Bingo跨物种必需基因架构/ch15-图拉普拉斯谱理论图卷积网络同构表达力与过平滑瓶颈.md)、[Ch16 图注意力网络(GAT/GATv2)、消息传递与几何等变图](docs/part6-图神经网络与Bingo跨物种必需基因架构/ch16-图注意力网络消息传递框架与三维几何等变图网络.md)、[Ch17 Bingo全拆解：ESM-2耦合图注意力、对抗训练与迁移](docs/part6-图神经网络与Bingo跨物种必需基因架构/ch17-Bingo架构全拆解ESM2耦合图注意力对抗训练与零样本迁移.md) |
| **第七篇：先验拟合网络(PFN)与TabPFN表格基础模型** | `Ch18–Ch19` | [Ch18 先验数据拟合网络、摊销贝叶斯ICL与分布回归头](docs/part7-先验拟合网络与TabPFN表格基础模型/ch18-先验数据拟合网络摊销贝叶斯上下文学习与分布回归头.md)、[Ch19 TabPFN v1/v2剖析：二维交替注意力与随机属性词元](docs/part7-先验拟合网络与TabPFN表格基础模型/ch19-TabPFN深度剖析二维交替注意力随机词元与表格基础模型.md) |
| **第八篇：几何扩散生成、可解释归因与科学评测边界** | `Ch20–Ch23` | [Ch20 变分自编码器、分数匹配扩散与条件流匹配](docs/part8-几何扩散生成可解释归因与科学评测边界/ch20-变分自编码器分数匹配扩散模型与条件流匹配.md)、[Ch21 三角乘法更新、Pairformer与AlphaFold3扩散架构](docs/part8-几何扩散生成可解释归因与科学评测边界/ch21-三角乘法更新Pairformer与AlphaFold3全原子扩散架构.md)、[Ch22 可解释AI：博弈论SHAP、积分梯度与GNNExplainer](docs/part8-几何扩散生成可解释归因与科学评测边界/ch22-可解释人工智能博弈论SHAP积分梯度与GNNExplainer.md)、[Ch23 科学ML评测：同源泄漏防控、分布外泛化与保形预测](docs/part8-几何扩散生成可解释归因与科学评测边界/ch23-科学机器学习严苛验证同源泄漏防控分布外泛化与保形预测.md) |

---

## 本地预览、校验与单文件导出

安装依赖：

```powershell
python -m pip install -r requirements-book.txt
```

本地实时预览：

```powershell
python -X utf8 -m mkdocs serve
```

完整四步校验与构建流水线：

```powershell
python -X utf8 scripts/check_paper_figures.py
python -X utf8 scripts/check_book_integrity.py
python -X utf8 -m mkdocs build --strict --site-dir build/site
python -X utf8 scripts/export_book.py
```

导出产物为 `build/现代AI架构原理-完整书稿.html`（内嵌全文、深靛石板蓝学术排版样式、61 幅开放获取文献/百科原图与 16 幅 CNS 架构图谱，支持离线章节筛选、灯箱放大看图、折叠自测展开/收起及打印导出 PDF）与 `build/book-validation.json`。
