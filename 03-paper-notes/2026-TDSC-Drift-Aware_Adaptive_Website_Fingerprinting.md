---
type: paper
title_original: "Drift-Aware Adaptive Website Fingerprinting"
title_cn: "漂移感知的自适应网站指纹识别"
authors: ["Zhengge Yi", "Tengyao Li", "Jingxi Zhang", "Yifei Meng", "Xiangyang Luo"]
year: 2026
venue: "TDSC"
doi: "10.1109/TDSC.2026.3723526"
url: "https://doi.org/10.1109/TDSC.2026.3723526"
pdf: "00-inbox/PDFs/2026-TDSC-Drift-Aware_Adaptive_Website_Fingerprinting.pdf"
mineru_md: "02-parsed-markdown/2026-TDSC-Drift-Aware_Adaptive_Website_Fingerprinting.md"
status: processed
reading_level: L2
research_area: ["website fingerprinting"]
task: [unknown]
method: ["unknown"]
dataset: [unknown]
code: unknown
legacy_code_reference: "https://github.com/XinhaoDeng/Website-Fingerprinting-Library"
relevance: medium
created: "2026-10-26"
updated: "2026-12-28"
citation_status: "published"
citation_key: "yi2026drift"
publication_checked: "2026-12-28"
publication_title: "Drift-Aware Adaptive Website Fingerprinting"
publication_container: "IEEE Transactions on Dependable and Secure Computing"
volume: "23"
issue: "6"
pages: "12492-12507"
paper_id: TP-00312
---

# Drift-Aware Adaptive Website Fingerprinting

## 0. 论文基础信息
|项目|内容|
|---|---|
|原文标题|Drift-Aware Adaptive Website Fingerprinting|
|作者|Zhengge Yi, Tengyao Li, Jingxi Zhang, Yifei Meng, Xiangyang Luo|
|年份|2026|
|会议/期刊|TDSC|
|研究方向|website fingerprinting|
|方法关键词|unknown|
|数据集|Tor 时间漂移数据，闭集、开放集和流式评价分开。|
|是否开源|unknown|

## 1. 一句话总结

> Aion 关注适配模型及分时间评估。

## 2. 摘要翻译
### 2.1 摘要原文
Website fingerprinting (WF) attacks infer websites visited by Tor users from encrypted traffic metadata. Deeplearning-based WF attacks achieve high accuracy under controlled conditions but degrade substantially under traffic drift, where the deployment distribution progressively deviates from the training distribution. Recent unsupervised self-training methods address this problem by using high-confidence predictions on unlabeled drifted traffic as pseudo-labels to refine deployed models. However, fixed unsupervised adaptation strategies cannot adequately handle heterogeneous drift across websites, and severely drifted classes may fail to produce reliable pseudo-labels, resulting in persistent adaptation blind spots. We propose Aion, a hybrid drift-aware adaptive WF framework that combines unsupervised self-training with limited labeled target-domain supervision for continuous deployment under traffic drift. Aion dynamically regulates the source-domain constraint according to measured distributional divergence, broadens pseudo-label coverage through dual-classifier collaborative generation to accelerate performance recovery, and selectively restores supervision for classes where purely unsupervised adaptation fails. Extensive experiments on real Tor traces across multiple drift scenarios show that Aion consistently outperforms existing methods. Under 270 days of real-world traffic drift, Aion achieves F1-scores of 88.14%, 82.84%, and 86.32% in the closed-world, open-world, and streaming settings, exceeding the best baselines by 5.87, 8.90, and 10.92 percentage points, respectively.
### 2.2 中文译述

网站指纹随采集时间变化。无标签适配对不同类别的覆盖不均，直接用平均分难以发现持续失效的类别。以源域表示、目标期未标注流与可选少量目标标签为输入，依分布差异调整源域约束，双分类器提供伪标签，对覆盖不足的类别选择性补充监督，得到适配模型及分时间评估。

## 3. 方法动机

与 Proteus 对照时保持目标标签预算和漂移间隔一致，标注策略本身也要比较。

## 4. 方法设计

| 输入 | 处理 | 输出 |
| --- | --- | --- |
| 源域表示、目标期未标注流与可选少量目标标签 | 依分布差异调整源域约束，双分类器提供伪标签，对覆盖不足的类别选择性补充监督 | 适配模型及分时间评估 |

## 5. 与其他方法对比

270 天漂移下的三种 F1 依次为 88.14%、82.84%、86.32%（摘要）。第 10 页闭集对照 Proteus 为 82.27%。另见第 14 页 35 标签预算比较。

## 6. 实验表现与优势

### 6.1 评价材料与口径

Tor 时间漂移数据，闭集、开放集和流式评价分开。 [[00-inbox/PDFs/2026-TDSC-Drift-Aware_Adaptive_Website_Fingerprinting.pdf#page=10|PDF 第 10 页]]。

### 6.7 局限性

明确每个设置使用的标签数与请求时间，目标适配窗不能与目标测试窗重叠。

## 7. 学习与应用

### 7.1 产物线索

unknown。原链接为基线复现库，不作为本文代码。

### 7.2 复核入口

[[target-access]]。见 [[00-dashboard/targeted-review-20261228|本批对照表]]。

## 8. 总结

网站指纹随采集时间变化。依分布差异调整源域约束，双分类器提供伪标签，对覆盖不足的类别选择性补充监督。

## 9. Obsidian 知识链接
- [[04-concepts/traffic-classification]]
- [[method-comparison-table]]

## 10. 证据记录
|观点|依据|位置|
|---|---|---|
|Aion 的评价范围|Tor 时间漂移数据，闭集、开放集和流式评价分开。|[[00-inbox/PDFs/2026-TDSC-Drift-Aware_Adaptive_Website_Fingerprinting.pdf#page=10\|PDF 第 10 页]]|

## 11. 原始资料链接
- PDF：[[00-inbox/PDFs/2026-TDSC-Drift-Aware_Adaptive_Website_Fingerprinting.pdf|PDF 原文]]
- MinerU：[[02-parsed-markdown/2026-TDSC-Drift-Aware_Adaptive_Website_Fingerprinting]]

## 12. 后续问题
- 明确每个设置使用的标签数与请求时间，目标适配窗不能与目标测试窗重叠。复查范围见 [[00-dashboard/targeted-review-20261228]]。

## 13. 抽取质量与证据核验
- MinerU 文本可能存在连字符断行、特殊符号替换、公式或表格结构丢失等问题；涉及方法细节、数值和专有名词的内容需回看 PDF。
- DOI、原文链接和代码字段已依据批次元数据及解析文本补入；未发现明确代码仓库时保留 `unknown`。
- 2026-12-28 根据本地 PDF 更新中文译述和实验范围。摘要汇总值与正文具体实验分列，未核实的材料不补值。

## 2026-12-28　出版题录

[IEEE Transactions on Dependable and Secure Computing](https://doi.org/10.1109/TDSC.2026.3723526)，2026, 23(6), 12492–12507。

## 2026-12-28　跨论文机制对读

以下为复核建议，比较范围以链接的原表为准。

- **时序适配**。[[03-paper-notes/2026-TDSC-AURORA-ETC__Lifelong_Encrypted_Traffic_Classification_Through_Self-Supervised_Pretraining_and_AutoML-Guided_Adaptation|AURORA-ETC]] p. 13（本地存档） 与 本篇 [[00-inbox/PDFs/2026-TDSC-Drift-Aware_Adaptive_Website_Fingerprinting.pdf#page=9|p. 9]]。顺序窗口和自然天跨度不能直接换算。固定标签到达时刻并隔离适配与测试样本。 [[target-access]]

[[09-claims/mechanism-comparisons|机制对读索引]]

**相邻工作**　[[03-paper-notes/2026-TON-SRViT__A_Robust_Online_Encrypted_Traffic_Classification_Based_on_Vision_Transformer|SRViT：基于视觉 Transformer 的鲁棒在线加密流量分类]]。对读重点为更新权限与时间留出。
