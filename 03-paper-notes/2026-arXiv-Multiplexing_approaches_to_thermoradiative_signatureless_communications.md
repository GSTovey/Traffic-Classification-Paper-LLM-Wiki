---
type: paper
title_original: "Multiplexing approaches to thermoradiative signatureless communications"
title_cn: "热辐射通信的复用方式及可观察性"
authors: ["Valerii Radchenkov", "Peter J. Reece", "Stephen P. Bremner", "Nicholas J. Ekins-Daukes", "Michael P. Nielsen"]
year: 2026
venue: arXiv
doi: "10.48550/arXiv.2609.21353"
url: "https://arxiv.org/abs/2609.21353v1"
pdf: "00-inbox/PDFs/2026-arXiv-Multiplexing_approaches_to_thermoradiative_signatureless_communications.pdf"
mineru_md: "02-parsed-markdown/2026-arXiv-Multiplexing_approaches_to_thermoradiative_signatureless_communications.md"
status: processed
reading_level: L2
research_area: ["光学通信"]
task: ["评估热辐射通信的可观测边界"]
method: ["热辐射原型测量"]
dataset: ["实验室中红外器件与观测设置"]
code: unknown
relevance: medium
created: "2026-09-29"
updated: "2026-12-28"
citation_status: "preprint"
citation_key: "unknown2026multiplexing"
publication_checked: "2026-12-28"
archived_preprint_url: "https://arxiv.org/abs/2609.21353v1"
paper_id: TP-00296
---

# Multiplexing approaches to thermoradiative signatureless communications

## 0. 论文基础信息
| 项目 | 内容 |
|---|---|
| 原文标题 | Multiplexing approaches to thermoradiative signatureless communications |
| 年份 | 2026 |
| 会议/期刊 | arXiv |
| PDF | [[00-inbox/PDFs/2026-arXiv-Multiplexing_approaches_to_thermoradiative_signatureless_communications.pdf]] |
| MinerU Markdown | [[02-parsed-markdown/2026-arXiv-Multiplexing_approaches_to_thermoradiative_signatureless_communications]] |
| 作者 | Valerii Radchenkov, Peter J. Reece, Stephen P. Bremner, Nicholas J. Ekins-Daukes, Michael P. Nielsen |
| DOI | [10.48550/arXiv.2609.21353](https://doi.org/10.48550/arXiv.2609.21353) |

## 1. 一句话总结

作者以实验室原型分析热辐射传输在不同观测能力下的可辨识性。

## 2. 摘要原文
Using mid-infrared emission from semiconductor devices for covert communications remains a relatively unexplored and yet promising opportunity. The phenomenon of negative luminescence allows for a method of signatureless covert communications where the net infrared emission of an emitting optoelectronic device is balanced to be identical to the ambient thermal background. In this work we provide a practical demonstration of covert data transfer over a thermoradiative channel with data rates up to 100 kbps. In addition, we demonstrate several additional multiplexing techniques that make the proposed thermoradiative communications method more secure against interception by achieving zero instantaneous optical emission, while remaining detectable if a suficiently spatially or spectrally discerning observation is utilised. Finally, we discuss various application scenarios in which the proposed methods can be used to achieve secure signatureless communications.

## 3. 方法分析

在作者的中红外器件与观测条件下，分别测量传输速率及观测端能否区分辐射。

## 4. 实验表现

- 研究对象：实验室中红外器件与观测设置。
- 作者报告：摘要报告实验原型速率最高 100 kbps，并指出空间或光谱分辨率足够时仍可观察。
- 原文位置：[[02-parsed-markdown/2026-arXiv-Multiplexing_approaches_to_thermoradiative_signatureless_communications|原文解析稿]] · 摘要与原型测量。

## 5. 局限性与复现建议

速率和可观测性依赖实验器件、背景与传感能力。结果为实验室原型证据。

## 6. 知识链接
- [[04-concepts/traffic-classification]]
- [[encrypted-traffic-analysis]]

## 7. 证据状态

本页摘要区属于论文级记录。正文方法与结果已对照 [[02-parsed-markdown/2026-arXiv-Multiplexing_approaches_to_thermoradiative_signatureless_communications|原文解析稿]] · 摘要与原型测量。可引用的结论须保留所列实验条件。

## 深度分析（并行深度分析更新 2026-09-29）

### 方法、实验与证据
工作研究负发光中红外热辐射隐蔽通信的频率/波长复用，以降低瞬时发射特征并支持多路传输；当前更偏物理原理与实验演示，链路距离、误码和对抗检测证据有限。

### 横向联动与局限
- 该论文可联动 [[method-comparison-table]]、[[narrative-pattern-comparison]] 与相关任务/方法页；当前仅追加证据，不改写既有结论。
- 复现/引用前需核对 MinerU 表格、官方 PDF 与代码仓库；未从正文稳定提取的字段保留 unknown。
- 证据等级：摘要与方法/实验章节可定位；跨论文比较不据此自动推断因果或部署保证。

## 历史自动摘录

> 早期入库生成的字段和占位段落。现行记录见上文。

```markdown
title_cn: ""
research_area: []
task: []
method: []
dataset: []

## 1. 一句话总结
> 基于 MinerU 提取结果的待深读论文记录；具体贡献需结合全文核验。


## 3. 方法分析
- 输入：论文所研究的网络流量、协议、系统或安全数据（以全文为准）。
- 处理：论文提出的方法或分析流程（摘要级自动提取，待核验）。
- 输出：分类、检测、预测、攻击/防御或系统验证结果。


## 4. 实验表现
- 数据集：待从全文核验。
- Baseline：unknown。
- 指标与数值：不补造，待表格核验。


## 5. 局限性与复现建议
- 当前笔记完成自动入库和摘要级分析，未替代人工深读。
- 先核验数据来源、代码状态、划分和指标，再决定复现等级。


## 7. 证据状态
- MinerU：已完成；解析质量需人工抽查。
- Bib 元数据：待官方 API/论文首页核验。



## 深度分析（自动证据提取，需人工复核）

### 研究问题与证据
- 主题线索：tor, covert。
- 摘要证据：Using mid-infrared emission from semiconductor devices for covert communications remains a relatively unexplored and yet promising opportunity. The phenomenon of negative luminescence allows for a method of signatureless covert communications where the net infrared emission of an emitting optoelectronic device is balanced to be identical to the ambient thermal background. In this work we provide a practical demonstration of covert data transfer over a thermoradiative channel with data rates up to 100 kbps. In addition, we demonstrate several additional multiplexing techniques that make the proposed thermoradiative communications method more secure against interception by achieving zero instantaneous optical emission, while remaining detectable if a suficiently spatially or spectrally discerning observation is utilised. Finally, we discuss various application scenarios in which the proposed methods can be used to achieve secure signatureless communications. Keywords: mid-infrared communication, thermoradiative diodes, negative luminescence

### 方法机制
正文方法段落未稳定提取；需打开 MinerU 原文核验输入、处理和输出。

### 实验与结果
实验段落未稳定提取；不补造数据集、baseline、指标或数值。

### 局限与复现
论文局限段落未稳定提取；复现前需核验数据划分、随机种子、代码和运行环境。

### 开源与证据等级
- 代码线索：未检测到明确 GitHub 线索。
- 当前分析等级：L2→深度补充；所有未被正文片段直接支持的判断均保留为待核验。


```
