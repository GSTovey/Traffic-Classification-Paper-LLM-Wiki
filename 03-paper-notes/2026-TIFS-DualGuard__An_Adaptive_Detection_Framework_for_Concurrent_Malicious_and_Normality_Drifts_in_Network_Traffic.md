---
type: paper
title_original: "DualGuard: An Adaptive Detection Framework for Concurrent Malicious and Normality Drifts in Network Traffic"
title_cn: "DualGuard：面向恶意与正常流量同时漂移的自适应检测"
authors: ["Xingkai Kang", "Jiang Xie", "Tao Yin", "Hongbo Xu", "Peishuai Sun", "Zijian Zhang", "Liehuang Zhu", "Shuhao Li", "Xiaochun Yun"]
year: 2026
venue: "TIFS"
doi: "10.1109/TIFS.2026.3744632"
url: "https://doi.org/10.1109/TIFS.2026.3744632"
pdf: "00-inbox/PDFs/2026-TIFS-DualGuard__An_Adaptive_Detection_Framework_for_Concurrent_Malicious_and_Normality_Drifts_in_Network_Traffic.pdf"
mineru_md: "02-parsed-markdown/2026-TIFS-DualGuard__An_Adaptive_Detection_Framework_for_Concurrent_Malicious_and_Normality_Drifts_in_Network_Traffic.md"
status: processed
reading_level: L2
research_area: ["encrypted traffic"]
task: ["malicious traffic detection"]
method: ["unknown"]
dataset: ["论文未明确说明"]
code: "https://github.com/ghostghost66/DualGuard"
relevance: medium
created: "2026-10-26"
updated: "2026-12-28"
citation_status: "published"
citation_key: "kang2026dualguard"
publication_checked: "2026-12-28"
publication_title: "DualGuard: An Adaptive Detection Framework for Concurrent Malicious and Normality Drifts in Network Traffic"
publication_container: "IEEE Transactions on Information Forensics and Security"
volume: "21"
pages: "9620-9635"
paper_id: TP-00320
---

# DualGuard: An Adaptive Detection Framework for Concurrent Malicious and Normality Drifts in Network Traffic

## 0. 论文基础信息
| 项目 | 内容 |
|---|---|
| 原文标题 | DualGuard: An Adaptive Detection Framework for Concurrent Malicious and Normality Drifts in Network Traffic |
| 中文标题 | unknown |
| 作者 | unknown |
| 年份 | 2026 |
| 会议/期刊 | TIFS |
| 研究方向 | encrypted traffic |
| 任务类型 | malicious traffic detection |
| 方法关键词 | 论文未明确说明 |
| 数据集 | 论文未明确说明 |
| 是否开源 | unknown |
| PDF | [[00-inbox/PDFs/2026-TIFS-DualGuard__An_Adaptive_Detection_Framework_for_Concurrent_Malicious_and_Normality_Drifts_in_Network_Traffic.pdf]] |
| MinerU Markdown | [[02-parsed-markdown/2026-TIFS-DualGuard__An_Adaptive_Detection_Framework_for_Concurrent_Malicious_and_Normality_Drifts_in_Network_Traffic]] |

## 1. 一句话总结

> DualGuard 将已有分类器的流表征和后续样本用于评估漂移来源判断及更新后的检测结果。

## 2. 摘要翻译
### 2.1 摘要原文
Machine learning-based malware detection systems face a critical challenge from concept drift in dynamic environments where network traffic patterns constantly evolve. While existing research predominantly focuses on isolated drift types, real-world deployments must contend with a dual-drift scenario: the simultaneous evolution of both malicious mutational drift (MMD) from new malware families and normality drift (ND) from changing normal network traffic. Through a comprehensive decade-long empirical analysis, we reveal that spatial ND degrades detection performance more severely than temporal ND, and that multi-class classification and binary anomaly detection paradigms exhibit distinct vulnerabilities to these drifts.
### 2.2 中文译述

新恶意家族和正常环境迁移都可能产生离群流量。仅以距旧分布的远近决定更新，会混淆两个来源。作者层次对比学习构造表示，以中位数绝对偏差辅助门控，再对簇分配标注预算。表 VIII 中 DAPT2020 的 SVM 由不更新时 F1 66.29% 变为 87.93%，同期 FPR 从 74.01% 降至 31.23%。

## 3. 方法动机

### 3.4 问题发现路径

新恶意家族和正常环境迁移都可能产生离群流量。仅以距旧分布的远近决定更新，会混淆两个来源。由此要区分的实验条件见 [[decision-or-representation]]。

### 3.5 可检验问题

正常环境迁移和新家族同时出现时，门控能否区分两类变化？

## 4. 方法设计

| 输入 | 处理 | 输出 |
| --- | --- | --- |
| 已有分类器的流表征和后续样本 | 层次对比学习构造表示，以中位数绝对偏差辅助门控，再对簇分配标注预算 | 漂移来源判断及更新后的检测结果 |

## 5. 与其他方法对比

先拆开正常背景变化和恶意家族变化，再固定专家标注量与更新频次。

## 6. 实验表现与优势

### 6.1 实验范围

第 10 页表 II 区分场景。表 VIII 关注时间与空间正常性漂移并存的异常检测，不能当成新家族实验。

### 6.5 关键结果

表 VIII 中 DAPT2020 的 SVM 由不更新时 F1 66.29% 变为 87.93%，同期 FPR 从 74.01% 降至 31.23%。 [[00-inbox/PDFs/2026-TIFS-DualGuard__An_Adaptive_Detection_Framework_for_Concurrent_Malicious_and_Normality_Drifts_in_Network_Traffic.pdf#page=12|p. 12]]。

### 6.7 局限性

相对改善不代表已满足低误报工作点。

## 7. 学习与应用

产物线索为 https://github.com/ghostghost66/DualGuard 本轮未运行论文代码。相关对照见 [[decision-or-representation]]。

## 8. 总结

相对改善不代表已满足低误报工作点。先拆开正常背景变化和恶意家族变化，再固定专家标注量与更新频次。

## 9. Obsidian 知识链接
- [[encrypted-traffic-analysis]]
- [[04-concepts/traffic-classification]]
- [[method-comparison-table]]

## 10. 证据记录

| 研究对象 | 来源 | 范围 |
| --- | --- | --- |
| DualGuard | [[00-inbox/PDFs/2026-TIFS-DualGuard__An_Adaptive_Detection_Framework_for_Concurrent_Malicious_and_Normality_Drifts_in_Network_Traffic.pdf#page=12\|p. 12]] | 第 10 页表 II 区分场景。表 VIII 关注时间与空间正常性漂移并存的异常检测，不能当成新家族实验。 |

## 11. 原始资料链接

[[00-inbox/PDFs/2026-TIFS-DualGuard__An_Adaptive_Detection_Framework_for_Concurrent_Malicious_and_Normality_Drifts_in_Network_Traffic.pdf|PDF 原文]] · [[02-parsed-markdown/2026-TIFS-DualGuard__An_Adaptive_Detection_Framework_for_Concurrent_Malicious_and_Normality_Drifts_in_Network_Traffic|解析稿]]

## 12. 后续问题

正常环境迁移和新家族同时出现时，门控能否区分两类变化？ [[00-dashboard/targeted-review-20261228|专题对读]]

## 13. 抽取质量与证据核验
- MinerU 文本可能存在连字符断行、特殊符号替换、公式或表格结构丢失等问题；涉及方法细节、数值和专有名词的内容需回看 PDF。
- DOI、原文链接和代码字段已依据批次元数据及解析文本补入；未发现明确代码仓库时保留 `unknown`。
- 2026-12-28 核对本地原文。摘要层自报结果与表内工作点须分开引用。

## 2026-12-28　出版题录

[IEEE Transactions on Information Forensics and Security](https://doi.org/10.1109/TIFS.2026.3744632)，2026, 21, 9620–9635。

**相邻工作**　[[03-paper-notes/2026-TDSC-AURORA-ETC__Lifelong_Encrypted_Traffic_Classification_Through_Self-Supervised_Pretraining_and_AutoML-Guided_Adaptation|AURORA-ETC：基于自监督预训练和 AutoML 导向适配的终身加密流]]。对读重点为时间顺序与目标监督。
