---
type: paper
title_original: "Fighting the Enemy Within: Traffic Semantics-Driven Framework Against Noisy Labels for Robust Traffic Classification"
title_cn: "面向噪声标签的流量语义驱动鲁棒分类框架"
authors: ["Mingwei Zhan", "Ruijie Zhao", "Xianwen Deng", "Zhi Xue", "Qi Li", "Zhuotao Liu", "Guang Cheng", "Ke Xu"]
year: 2026
venue: "TON"
doi: "10.1109/TON.2026.3739909"
url: "https://doi.org/10.1109/TON.2026.3739909"
pdf: "00-inbox/PDFs/2026-TON-Fighting_the_Enemy_Within__Traffic_Semantics-Driven_Framework_Against_Noisy_Labels_for_Robust_Traffic_Classification.pdf"
mineru_md: "02-parsed-markdown/2026-TON-Fighting_the_Enemy_Within__Traffic_Semantics-Driven_Framework_Against_Noisy_Labels_for_Robust_Traffic_Classification.md"
status: processed
reading_level: L2
research_area: ["encrypted traffic"]
task: ["traffic classification"]
method: ["unknown"]
dataset: ["ISCX"]
code: "https://github.com/NSSL-SJTU/FlowRefinerPlus"
relevance: medium
created: "2026-10-26"
updated: "2026-11-20"
paper_id: TP-00329
---

# Fighting the Enemy Within: Traffic Semantics-Driven Framework Against Noisy Labels for Robust Traffic Classification

## 0. 论文基础信息
| 项目 | 内容 |
|---|---|
| 原文标题 | Fighting the Enemy Within: Traffic Semantics-Driven Framework Against Noisy Labels for Robust Traffic Classification |
| 中文标题 | unknown |
| 作者 | unknown |
| 年份 | 2026 |
| 会议/期刊 | TON |
| 研究方向 | encrypted traffic |
| 任务类型 | traffic classification |
| 方法关键词 | 论文未明确说明 |
| 数据集 | ISCX |
| 是否开源 | unknown |
| PDF | [[00-inbox/PDFs/2026-TON-Fighting_the_Enemy_Within__Traffic_Semantics-Driven_Framework_Against_Noisy_Labels_for_Robust_Traffic_Classification.pdf]] |
| MinerU Markdown | [[02-parsed-markdown/2026-TON-Fighting_the_Enemy_Within__Traffic_Semantics-Driven_Framework_Against_Noisy_Labels_for_Robust_Traffic_Classification]] |

## 1. 一句话总结

> FlowRefiner+ 将带噪流量标签与包序列用于评估抗标签噪声分类结果。

## 2. 摘要翻译
### 2.1 摘要原文
Network traffic classification is essential for network management and security. In recent years, deep learning (DL) algorithms have emerged as essential tools for classifying complex traffic. However, they rely heavily on high-quality labeled training data. In practice, traffic data is often noisy due to human error or inaccurate automated labeling, which could render classification unreliable and lead to severe consequences. Although some studies have alleviated the label noise issue in specific scenarios, they are difficult to generalize to general traffic classification tasks due to the inherent semantic complexity of traffic data. In this paper, we propose FLOWREFINER<sup>+</sup>, a robust and general traffic classification framework against label noise. FLOWREFINER<sup>+</sup> consists of three core components: a traffic semantics-driven noise detector, a confidence-guided label correction mechanism, and a cross-granularity robust classifier. First, the noise detector utilizes traffic semantics extracted from a pre-trained encoder to identify mislabeled flows. Next, the confidence-guided label correction module fine-tunes a label predictor to correct noisy labels and construct refined flows. Finally, the cross-granularity robust classifier learns generalized patterns of both flow-level and packet-level, improving classification robustness against noisy labels. We evaluate our method on six traffic datasets with various classification scenarios across varying noise ratios and types. Experimental results demonstrate that FLOWREFINER<sup>+</sup> mitigates the impact of label noise and consistently outperforms state-ofthe-art baselines by a large margin. The code is available at https://github.com/NSSL-SJTU/FlowRefinerPlus
### 2.2 中文译述

自动标注造成的噪声可能来自流级归属，也可能来自包级内容偏差。作者检测可能错误的标注，修正后联合学习包与流粒度表示。论文报告跨多个噪声类型的改进。对照时需保留每种噪声生成条件与比例。

## 3. 方法动机

### 3.4 问题发现路径

自动标注造成的噪声可能来自流级归属，也可能来自包级内容偏差。由此要区分的实验条件见 [[cohort-retention]]。

### 3.5 可检验问题

真实标签错配下，纠错相对简单剔除能多保留多少样本？

## 4. 方法设计

| 输入 | 处理 | 输出 |
| --- | --- | --- |
| 带噪流量标签与包序列 | 检测可能错误的标注，修正后联合学习包与流粒度表示 | 抗标签噪声分类结果 |

## 5. 与其他方法对比

与 TraCare 的过滤实验分开。一个改变标签质量，另一个改变样本留存与上下文。

## 6. 实验表现与优势

### 6.1 实验范围

六个数据集，表 IV 比较不同噪声比例下的标签噪声基线。

### 6.5 关键结果

论文报告跨多个噪声类型的改进。对照时需保留每种噪声生成条件与比例。 [[00-inbox/PDFs/2026-TON-Fighting_the_Enemy_Within__Traffic_Semantics-Driven_Framework_Against_Noisy_Labels_for_Robust_Traffic_Classification.pdf#page=9|p. 9]]。

### 6.7 局限性

人工注入噪声和真实标签错配未必具有相同结构。

## 7. 学习与应用

产物线索为 https://github.com/NSSL-SJTU/FlowRefinerPlus 本轮未运行论文代码。相关对照见 [[cohort-retention]]。

## 8. 总结

人工注入噪声和真实标签错配未必具有相同结构。与 TraCare 的过滤实验分开。一个改变标签质量，另一个改变样本留存与上下文。

## 9. Obsidian 知识链接
- [[encrypted-traffic-analysis]]
- [[04-concepts/traffic-classification]]
- [[method-comparison-table]]

## 10. 证据记录

| 研究对象 | 来源 | 范围 |
| --- | --- | --- |
| FlowRefiner+ | [[00-inbox/PDFs/2026-TON-Fighting_the_Enemy_Within__Traffic_Semantics-Driven_Framework_Against_Noisy_Labels_for_Robust_Traffic_Classification.pdf#page=9\|p. 9]] | 六个数据集，表 IV 比较不同噪声比例下的标签噪声基线。 |

## 11. 原始资料链接

[[00-inbox/PDFs/2026-TON-Fighting_the_Enemy_Within__Traffic_Semantics-Driven_Framework_Against_Noisy_Labels_for_Robust_Traffic_Classification.pdf|PDF 原文]] · [[02-parsed-markdown/2026-TON-Fighting_the_Enemy_Within__Traffic_Semantics-Driven_Framework_Against_Noisy_Labels_for_Robust_Traffic_Classification|解析稿]]

## 12. 后续问题

真实标签错配下，纠错相对简单剔除能多保留多少样本？ [[00-dashboard/targeted-review-20261228|专题对读]]

## 13. 抽取质量与证据核验
- MinerU 文本可能存在连字符断行、特殊符号替换、公式或表格结构丢失等问题；涉及方法细节、数值和专有名词的内容需回看 PDF。
- DOI、原文链接和代码字段已依据批次元数据及解析文本补入；未发现明确代码仓库时保留 `unknown`。
- 2026-12-28 核对本地原文。摘要层自报结果与表内工作点须分开引用。

**相邻工作**　[[03-paper-notes/2026-TDSC-Is_the_Data_Really_Noisy_Rethinking_Traffic_Filtering_for_Encrypted_Traffic_Classification|数据真的有噪声吗？重新审视加密流量分类中的流量过滤]]。对读重点为标签纠错和样本过滤。
