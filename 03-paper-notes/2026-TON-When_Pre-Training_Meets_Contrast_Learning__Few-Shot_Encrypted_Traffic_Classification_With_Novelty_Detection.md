---
type: paper
title_original: "When Pre-Training Meets Contrast Learning: Few-Shot Encrypted Traffic Classification With Novelty Detection"
title_cn: "预训练结合对比学习：少样本加密流量分类与新颖性检测"
authors: ["Lixin Zhao", "Changhao Wu", "Aimin Yu"]
year: 2026
venue: "TON"
doi: "10.1109/TON.2026.3674624"
url: "https://doi.org/10.1109/TON.2026.3674624"
pdf: "00-inbox/PDFs/2026-TON-When_Pre-Training_Meets_Contrast_Learning__Few-Shot_Encrypted_Traffic_Classification_With_Novelty_Detection.pdf"
mineru_md: "02-parsed-markdown/2026-TON-When_Pre-Training_Meets_Contrast_Learning__Few-Shot_Encrypted_Traffic_Classification_With_Novelty_Detection.md"
status: processed
reading_level: L2
research_area: ["encrypted traffic"]
task: ["traffic classification"]
method: ["unknown"]
dataset: ["ISCX"]
code: "unknown"
relevance: medium
created: "2026-10-26"
updated: "2026-11-20"
paper_id: TP-00334
---

# When Pre-Training Meets Contrast Learning: Few-Shot Encrypted Traffic Classification With Novelty Detection

## 0. 论文基础信息
| 项目 | 内容 |
|---|---|
| 原文标题 | When Pre-Training Meets Contrast Learning: Few-Shot Encrypted Traffic Classification With Novelty Detection |
| 中文标题 | unknown |
| 作者 | unknown |
| 年份 | 2026 |
| 会议/期刊 | TON |
| 研究方向 | encrypted traffic |
| 任务类型 | traffic classification |
| 方法关键词 | 论文未明确说明 |
| 数据集 | ISCX |
| 是否开源 | unknown |
| PDF | [[00-inbox/PDFs/2026-TON-When_Pre-Training_Meets_Contrast_Learning__Few-Shot_Encrypted_Traffic_Classification_With_Novelty_Detection.pdf]] |
| MinerU Markdown | [[02-parsed-markdown/2026-TON-When_Pre-Training_Meets_Contrast_Learning__Few-Shot_Encrypted_Traffic_Classification_With_Novelty_Detection]] |

## 1. 一句话总结

> 预训练与对比学习的少样本分类 将未标注预训练语料及部分有标签类别用于评估已知类判别及新类识别。

## 2. 摘要翻译
### 2.1 摘要原文
Encrypted trafic classification plays an important role on network security and network management. However, existing methods face two key limitations: they require large volumes of labeled data and are typically designed under the closed-world assumption. This paper presents a novel approach combining pre-training techniques with contrast learning to address the challenges of open-world encrypted trafic classification. Our method utilizes a BERT-based pre-training model to learn generic trafic representations from large-scale unlabeled encrypted trafic. In this stage, two pre-training tasks, the Masked BURST Model (MBM) and BURST Context Prediction (BCP), are introduced to capture both structural and contextual features of the trafic. Following this, a contrast learning strategy is applied on a small labeled dataset to learn a discriminative feature space, where trafic from the same category is clustered closely, and trafic from diferent categories is largely separated. This strong discriminative property enables high-accuracy classification of known trafic categories while detecting novel ones. Experimental results on five encrypted trafic classification tasks demonstrate that: 1) under full data conditions, our approach outperforms state-of-the-art methods with up to an 11.60% improvement in F1 score in both closedand open-world scenarios; 2) even when working in a few-shot mode, our method achieves the best performance in three out of five tasks in the closed-world setting and consistently outperforms the best methods by up to 9.99% in terms of F1 score in the open-world scenario.
### 2.2 中文译述

标注稀缺和遇到新类别会同时影响已知类表征与未知拒绝。作者以 BERT 学习流量表示，再用对比学习组织类内和类间关系。第 11 页报告开放世界少样本 F1 最高改善 9.99%。摘要指出闭集少样本在五项中的三项取得最佳结果。

## 3. 方法动机

### 3.4 问题发现路径

标注稀缺和遇到新类别会同时影响已知类表征与未知拒绝。由此要区分的实验条件见 [[open-world-budget]]。

### 3.5 可检验问题

从每类固定百分比改成固定条数后，各类表现怎样变化？

## 4. 方法设计

| 输入 | 处理 | 输出 |
| --- | --- | --- |
| 未标注预训练语料及部分有标签类别 | 以 BERT 学习流量表示，再用对比学习组织类内和类间关系 | 已知类判别及新类识别 |

## 5. 与其他方法对比

同时报告各类标签数、未见类设置及预训练重叠，按同预算对齐基线。

## 6. 实验表现与优势

### 6.1 实验范围

五个任务，闭集与开放世界分列。本文 K-shot 指训练集中各类抽取 K%，并非每类 K 条。

### 6.5 关键结果

第 11 页报告开放世界少样本 F1 最高改善 9.99%。摘要指出闭集少样本在五项中的三项取得最佳结果。 [[00-inbox/PDFs/2026-TON-When_Pre-Training_Meets_Contrast_Learning__Few-Shot_Encrypted_Traffic_Classification_With_Novelty_Detection.pdf#page=8|p. 8]]。

### 6.7 局限性

相同 K% 对应不同绝对样本数。

## 7. 学习与应用

产物线索为 unknown。本轮未运行论文代码。相关对照见 [[open-world-budget]]。

## 8. 总结

相同 K% 对应不同绝对样本数。同时报告各类标签数、未见类设置及预训练重叠，按同预算对齐基线。

## 9. Obsidian 知识链接
- [[encrypted-traffic-analysis]]
- [[04-concepts/traffic-classification]]
- [[method-comparison-table]]

## 10. 证据记录

| 研究对象 | 来源 | 范围 |
| --- | --- | --- |
| 预训练与对比学习的少样本分类 | [[00-inbox/PDFs/2026-TON-When_Pre-Training_Meets_Contrast_Learning__Few-Shot_Encrypted_Traffic_Classification_With_Novelty_Detection.pdf#page=8\|p. 8]] | 五个任务，闭集与开放世界分列。本文 K-shot 指训练集中各类抽取 K%，并非每类 K 条。 |

## 11. 原始资料链接

[[00-inbox/PDFs/2026-TON-When_Pre-Training_Meets_Contrast_Learning__Few-Shot_Encrypted_Traffic_Classification_With_Novelty_Detection.pdf|PDF 原文]] · [[02-parsed-markdown/2026-TON-When_Pre-Training_Meets_Contrast_Learning__Few-Shot_Encrypted_Traffic_Classification_With_Novelty_Detection|解析稿]]

## 12. 后续问题

从每类固定百分比改成固定条数后，各类表现怎样变化？ [[00-dashboard/targeted-review-20261228|专题对读]]

## 13. 抽取质量与证据核验
- MinerU 文本可能存在连字符断行、特殊符号替换、公式或表格结构丢失等问题；涉及方法细节、数值和专有名词的内容需回看 PDF。
- DOI、原文链接和代码字段已依据批次元数据及解析文本补入；未发现明确代码仓库时保留 `unknown`。
- 2026-12-28 核对本地原文。摘要层自报结果与表内工作点须分开引用。

**相邻工作**　[[03-paper-notes/2026-INFOCOM-PP-OpenNet__Privacy-Preserved_Open_Set_Classification_for_Network_Traffic|PP-OpenNet：保持隐私的网络流量开放集分类]]。对读重点为类别比例与绝对标签数。
