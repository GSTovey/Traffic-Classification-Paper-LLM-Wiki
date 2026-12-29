---
type: paper
title_original: "A Unified Oversampling-Based Imbalance Processing Framework for Network Traffic Anomaly Detection"
title_cn: "网络流量异常检测中基于过采样的不均衡统一处理"
authors: ["Ying Zhong", "Zhiliang Wang", "Xingang Shi", "Jiahai Yang", "Keqin Li"]
year: 2026
venue: "TDSC"
doi: "10.1109/TDSC.2026.3732576"
url: "https://doi.org/10.1109/TDSC.2026.3732576"
pdf: "00-inbox/PDFs/2026-TDSC-A_Unified_Oversampling-Based_Imbalance_Processing_Framework_for_Network_Traffic_Anomaly_Detection.pdf"
mineru_md: "02-parsed-markdown/2026-TDSC-A_Unified_Oversampling-Based_Imbalance_Processing_Framework_for_Network_Traffic_Anomaly_Detection.md"
status: processed
reading_level: L2
research_area: ["traffic classification", "traffic anomaly detection"]
task: [unknown]
method: ["oversampling"]
dataset: [unknown]
code: "unknown"
relevance: medium
created: "2026-10-26"
updated: "2026-12-28"
citation_status: "early_access"
citation_key: "zhong2026unified"
publication_checked: "2026-12-28"
publication_title: "A Unified Oversampling-Based Imbalance Processing Framework for Network Traffic Anomaly Detection"
publication_container: "IEEE Transactions on Dependable and Secure Computing"
pages: "1-18"
paper_id: TP-00310
---

# A Unified Oversampling-Based Imbalance Processing Framework for Network Traffic Anomaly Detection

## 0. 论文基础信息
|项目|内容|
|---|---|
|原文标题|A Unified Oversampling-Based Imbalance Processing Framework for Network Traffic Anomaly Detection|
|作者|Ying Zhong, Zhiliang Wang, Xingang Shi, Jiahai Yang, and Keqin Li Fellow, IEEE|
|年份|2026|
|会议/期刊|TDSC|
|研究方向|traffic classification, traffic anomaly detection|
|方法关键词|oversampling|
|数据集|Kitsune 等，二分类和多类增强分别报告。|
|是否开源|unknown|

## 1. 一句话总结

> HeteAUG 关注增广语料和下游分类结果。

## 2. 摘要翻译
### 2.1 摘要原文
Network anomaly detection can provide good protection for network devices. As a mainstream detection algorithm, machine learning/deep learning based intrusion detection systems face the serious impact of imbalanced network traffic training data. A large number of oversampling algorithms have been proposed for the augmentation of network anomaly detection algorithms, but the following problems still exist. In binary classification, it is difficult to learn the complete distribution of attack categories based on the existing imbalanced training set. In multiclassification, there is a problem of class overlap on top of the difficulty of learning the complete distribution. In the case where the generated traffic can be replayed, it is difficult to find a solution in the problem space that can cope with the imbalance based on effective feature space augmentation samples. For these reasons, we propose the HeteAUG model. On feature space augmentation, we combine interpolation-based and convolutional generative adversarial networks-based augmentation results in a heterogeneous form. For problem space augmentation, a heuristic search algorithm with constraints is used on the basis of effective feature space augmentation samples. Experiments show that our augmentation model outperforms other state-of-the-art (SOTA) models. Specifically, taking the complex Kitsune dataset as an example and using accuracy after augmentation as an evaluation metric, in binary augmentation, we outperform the SOTA algorithm by at least 6.1%. In multiclassification augmentation, we outperform the SOTA algorithm by at most 12.1%. In the augmentation of the binary classification problem space, we compare the accuracy of the classifiers before and after augmentation, and we outperform the imbalanced state by 33.5%. In addition, we discuss the on-the-ground deployment of the model and demonstrate its feasibility.
### 2.2 中文译述

异常检测训练集中的少数类覆盖不足，多类任务还面临类别重叠。以不平衡训练集与类别标签为输入，组合插值与生成式过采样，区分特征空间的增广与满足实际约束的样本，得到增广语料和下游分类结果。

## 3. 方法动机

统计层的稀有类补充与可回放样本是独立要求，二者各需质量指标。

## 4. 方法设计

| 输入 | 处理 | 输出 |
| --- | --- | --- |
| 不平衡训练集与类别标签 | 组合插值与生成式过采样，区分特征空间的增广与满足实际约束的样本 | 增广语料和下游分类结果 |

## 5. 与其他方法对比

作者对 Kitsune 二分类的增强后准确性报告至少 6.1% 的改善。此处沿用作者原相对表述，未换算为百分点。

## 6. 实验表现与优势

### 6.1 评价材料与口径

Kitsune 等，二分类和多类增强分别报告。 [[00-inbox/PDFs/2026-TDSC-A_Unified_Oversampling-Based_Imbalance_Processing_Framework_for_Network_Traffic_Anomaly_Detection.pdf#page=11|PDF 第 11 页]]。

### 6.7 局限性

只在训练侧增广，按原始父样本划分。另列原始测试分布下的少数类召回、误报和合成样本有效率。

## 7. 学习与应用

### 7.1 产物线索

unknown

### 7.2 复核入口

[[cohort-retention]]。见 [[00-dashboard/targeted-review-20261228|本批对照表]]。

## 8. 总结

异常检测训练集中的少数类覆盖不足，多类任务还面临类别重叠。组合插值与生成式过采样，区分特征空间的增广与满足实际约束的样本。

## 9. Obsidian 知识链接
- [[04-concepts/traffic-classification]]
- [[method-comparison-table]]

## 10. 证据记录
|观点|依据|位置|
|---|---|---|
|HeteAUG 的评价范围|Kitsune 等，二分类和多类增强分别报告。|[[00-inbox/PDFs/2026-TDSC-A_Unified_Oversampling-Based_Imbalance_Processing_Framework_for_Network_Traffic_Anomaly_Detection.pdf#page=11\|PDF 第 11 页]]|

## 11. 原始资料链接
- PDF：[[00-inbox/PDFs/2026-TDSC-A_Unified_Oversampling-Based_Imbalance_Processing_Framework_for_Network_Traffic_Anomaly_Detection.pdf|PDF 原文]]
- MinerU：[[02-parsed-markdown/2026-TDSC-A_Unified_Oversampling-Based_Imbalance_Processing_Framework_for_Network_Traffic_Anomaly_Detection]]

## 12. 后续问题
- 只在训练侧增广，按原始父样本划分。复查范围见 [[00-dashboard/targeted-review-20261228]]。

## 13. 抽取质量与证据核验
- MinerU 文本可能存在连字符断行、特殊符号替换、公式或表格结构丢失等问题；涉及方法细节、数值和专有名词的内容需回看 PDF。
- DOI、原文链接和代码字段已依据批次元数据及解析文本补入；未发现明确代码仓库时保留 `unknown`。
- 2026-12-28 根据本地 PDF 更新中文译述和实验范围。摘要汇总值与正文具体实验分列，未核实的材料不补值。

## 2026-12-28　出版题录

[IEEE Transactions on Dependable and Secure Computing](https://doi.org/10.1109/TDSC.2026.3732576)，2026, 1–18, Early Access。
