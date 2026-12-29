---
paper_id: TP-00356
type: paper
title_original: 'Brewing Under Pressure: More Realistic Tor Flow Correlation Considering Low FPRs'
title_cn: 低误报条件下更真实的 Tor 双侧流关联评估
authors:
- Haeseung Jeon
- Yeonseo Cho
- Nate Mathews
- Rob Jansen
- Marc Juarez
- Se Eun Oh
year: 2026
venue: CCS
doi: 10.1145/3830454.3846708
url: https://doi.org/10.1145/3830454.3846708
pdf: ''
mineru_md: ''
status: processed
reading_level: L3
research_area:
- Tor 双侧流关联隐私风险评估
task:
- Tor 双侧流关联隐私风险评估
method:
- 相关轨迹基准与密度感知序列表示
dataset:
- Correlated GTT23
- Correlated CellFlow
- DeepCoFFEA 既有基准
code: unknown
relevance: high
source_access: local-vault
extraction_scope: title-page
created: '2026-12-07'
updated: '2026-12-08'
---

# Brewing Under Pressure: More Realistic Tor Flow Correlation Considering Low FPRs

## 0. 论文基础信息

| 项目 | 内容 |
| --- | --- |
| 中文标题 | 低误报条件下更真实的 Tor 双侧流关联评估 |
| 作者 | Haeseung Jeon、Yeonseo Cho、Nate Mathews、Rob Jansen、Marc Juarez、Se Eun Oh |
| 发表 | CCS 2026 · ACM 正式版 |
| 研究方向 | Tor 双侧流关联隐私风险评估 |
| 方法 | 相关轨迹基准与密度感知序列表示 |
| 数据 | Correlated GTT23、Correlated CellFlow、DeepCoFFEA 既有基准 |
| 产物 | 见 §7 |
| PDF | [出版版本](https://doi.org/10.1145/3830454.3846708) |
| 解析稿 | 本地 MinerU 解析（首页题录及摘要，全文证据定位沿用 PDF） |

## 1. 一句话总结

> ESPRESSO 在 GTTCorr-All 的 ROC 上于候选对 FPR 10⁻⁵ 处报告 TPR 0.660（阈值协议）和 0.880（MLP 协议），该测试入口侧为转换轨迹。

## 2. 摘要翻译

### 2.1 摘要原文出处

[出版版本](https://doi.org/10.1145/3830454.3846708)，PDF 第 1 页。 [出版题录](https://doi.org/10.1145/3830454.3846708)

### 2.2 中文摘要译述

论文用更贴近实际 Tor 传输形态的轨迹评估双侧关联风险。ESPRESSO 的主要机制是密度感知的流表示，证据重点是候选对分母、低 FPR 行为和稀疏场景下的基线变化。原文明确拆分实测双侧配对与转换侧样本。

## 3. 方法动机

受控语料中的密集、重复访问可能掩盖真实 Tor 流量在时间、稀疏程度与候选池上的差异。§4 与 §6 先拆清轨迹来源和配对条件，再用独立 CellFlow 对照转换近似，并把低 FPR 与稀有正对纳入实验定义。

### 3.4 问题发现路径

从受控 Tor 配对基准到多样化实测分布，§4 首先检查数据来源、轨迹稀疏性和配对真值，§7 再检验标准曲线、域偏移与低正对基率。

### 3.5 科学假设形成

在给定测试候选池中，能保留稀疏轨迹事件的表征有望减少旧基线在低 FPR 区间的召回退化。能外推到独立实测配对，需要另有可比的观测和真值。

Table 1 和 §6.1 给出来源差异，Fig. 7(a) 报 GTTCorr-All 的候选对工作点，Fig. 9(d) 查基率变化。原文配对构造中有转换入口，双侧实测 CellFlow 需单列。

## 4. 方法设计

| 输入 | 处理 | 输出 | 目的 |
| --- | --- | --- | --- |
| Tor 两侧观测与参考配对 | 区分实测与转换形成的轨迹 | 可追溯评估语料 | 控制来源和标签差别 |
| 上述轨迹 | 比较不同时间密度的样本对序列表征的影响 | 关联分数统计 | 测试稀疏性引起的分布变化 |
| 分数和正负对参考标签 | 按基率、观测范围和采集域评估 | ROC 与 PR 指标 | 描述隐私风险与误配规模 |

### 机制与适用条件

关键区别是固定时间片在稀疏轨迹上可能只包含很少事件。作者将表示对照和整体关联评估分开，并用 DeepCoFFEA+ 检查窗口条件是否解释旧基线退化。Fig. 9 的变基率 PR-AUC 反映候选池变化后的全曲线行为，不能与某个冻结阈值的 PPV 互换。

### 4.5 进一步复核

候选对数比原轨迹数增长更快，多条负对可能共享原轨迹。防御侧比较两个低误报声明时，应报告原轨迹和候选对两个样本量、候选构造及阈值来源，并对真实配对和转换配对分层计算误差。

## 5. 与其他方法对比

与 DeepCorr、DeepCoFFEA、DeepCoFFEA+ 比较，按阈值与 MLP 两种文内评分协议解释。COSINT DHBCorr 的双侧条件和报告级身份另见 Tor 低误报前沿。与 NestTor 的单流 Tor-over-Proxy 检测属于不同统计单位。

## 6. 实验表现与优势

| 实验口径 | 说明 |
| --- | --- |
| 观测点 | Tor 入口侧和出口侧的双侧观测。GTTCorr-All 的出口是实测，配对入口由 CellShift 转换。CellFlow-All-GT 包含双侧实测真值。 |
| 评价单位 | 入口轨迹与出口轨迹构成的候选对 |
| 可用输入 | 双侧 Tor cell 方向与时间表征，以及用于实验配对的参考真值。 |
| 划分与访问条件 | GTTCorr-All 从 GTT23 第 1–13 周构造 10,000 训练实例与 9,000 测试实例。CellFlow 独立双侧对用于转换误差校核与跨采集偏移评估，另外控制观测预算和正对基率。 |
| 指标 | 候选对 FPR、TPR、ROC-AUC、变基率 PR-AUC |

### 关键结果

| 条件 | 指标 | 作者报告 | 对照与说明 | 原文位置 |
| --- | --- | --- | --- | --- |
| GTTCorr-All，标准设置、FPR 10⁻⁵ | TPR | 阈值协议 0.660，MLP 协议 0.880 | 阈值协议下 DeepCorr 0.028、DeepCoFFEA 0.000 | PDF 第 9 页，§7.2，Fig. 7(a) |
| 未匹配候选增加，正对基率 10⁻⁴ | PR-AUC | 0.921 | 论文另报在 10⁻⁵ 及以下出现退化 | PDF 第 11 页，§7.4，Fig. 9(d) |

### 局限性

§7.2 的低 FPR 点来自 ROC 扫描，属于转换配对主语料上的描述性工作点。跨网络实验、CellFlow 双侧真实真值与同域结果必须分引用。候选对的负例依赖同批轨迹，样本量大并不自动等于独立主体多。不同论文的 FPR 和吞吐量只有在候选构造、两侧可见性及计时环节一致时才能横比。

## 7. 学习与应用

### 7.1 产物状态

当前证据下未确认可访问的复现产物。

### 7.2 复核与迁移

用于防御评估时可审查是否记录两侧可见性、真实配对事件、未匹配轨迹比例和按原流分组的置信区间。与 COSINT 报告比较时先明确是描述性扫描、冻结工作点还是配对排序，再讨论两种结果能相互支撑的范围。

## 8. 总结

低误报断言要绑定到轨迹来源、配对真值、候选池规模和阈值取得方式。

## 9. Obsidian 知识链接

- [[04-concepts/anonymous-traffic-identification]]
- [[04-concepts/encrypted-traffic-analysis]]
- [[06-tasks/network-traffic-measurement]]
- [[07-surveys/survey-encrypted-traffic-analysis]]
- [[08-comparisons/method-comparison-table]]
- [[08-comparisons/dataset-comparison-table]]
- [[12-research-fronts/tor-over-proxy-low-fpr-detection]]

### 9.6 跨论文关联

[[03-paper-notes/2026-TIFS-IPv6_Address_Correlation_Attacks_on_Encrypted_Traffic_via_Self-Supervised_Contrastive_Learning|6Falcon]]、[[12-research-fronts/tor-over-proxy-low-fpr-detection|TorFront]]、[[03-paper-notes/2026-COSINT-北邮时金桥|COSINT]]。具体比较见 [[09-claims/contradictions#2026-12-08　跨论文融合复核|实验条件与交叉证据]]。

## 10. 证据记录

| 作者报告 | 实验条件 | 原文位置 | 证据 ID |
| --- | --- | --- | --- |
| 阈值协议 0.660，MLP 协议 0.880 | GTTCorr-All，标准设置、FPR 10⁻⁵ | PDF 第 9 页，§7.2，Fig. 7(a) | EV-20261207-0709 |

[[09-claims/proposition-index]] 的 `CLM-0709` 已于 2026-12-28 按原文条件签审。[[signoff-20261228|核验依据]]。

## 11. 原始资料链接

- [出版版本](https://doi.org/10.1145/3830454.3846708)
- 本地 MinerU 解析（首页题录及摘要，全文证据定位沿用 PDF）
- [DOI 题录](https://doi.org/10.1145/3830454.3846708)

解析范围为首页题录及摘要，全文证据定位沿用 PDF。

## 12. 后续问题

在独立的真实双侧配对、固定候选定义和验证折校准下，低误报结论是否仍成立？

## 13. 写作叙事与故事线分析

先呈现语料代表性与低基率之间的矛盾，接着用真实/转换配对校核和多个环境比较解释旧基线何时改变排序，最后给出低 FPR 和基率曲线。
