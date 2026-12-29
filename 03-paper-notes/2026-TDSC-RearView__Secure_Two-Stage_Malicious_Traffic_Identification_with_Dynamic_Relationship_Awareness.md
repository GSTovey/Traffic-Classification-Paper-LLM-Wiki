---
type: paper
title_original: "RearView: Secure Two-Stage Malicious Traffic Identification with Dynamic Relationship Awareness"
title_cn: "RearView：基于动态关系感知的两阶段恶意流量识别"
authors: ["Peng Fang", "Ziming Zhao", "Ziqi Yang", "Yixin Jiang", "Wenqian Xu", "Zhihong Liang", "Fan Zhang"]
year: 2026
venue: "TDSC"
doi: "10.1109/TDSC.2026.3720570"
url: "https://doi.org/10.1109/TDSC.2026.3720570"
pdf: "00-inbox/PDFs/2026-TDSC-RearView__Secure_Two-Stage_Malicious_Traffic_Identification_with_Dynamic_Relationship_Awareness.pdf"
mineru_md: "02-parsed-markdown/2026-TDSC-RearView__Secure_Two-Stage_Malicious_Traffic_Identification_with_Dynamic_Relationship_Awareness.md"
status: processed
reading_level: L2
research_area: ["encrypted traffic"]
task: ["malicious traffic detection"]
method: ["unknown"]
dataset: ["UNSW-NB15, CrossAttack"]
code: "unknown"
relevance: medium
created: "2026-10-26"
updated: "2026-12-28"
citation_status: "published"
citation_key: "fang2026rearview"
publication_checked: "2026-12-28"
publication_title: "RearView: Secure Two-Stage Malicious Traffic Identification with Dynamic Relationship Awareness"
publication_container: "IEEE Transactions on Dependable and Secure Computing"
volume: "23"
issue: "6"
pages: "12165-12180"
paper_id: TP-00318
---

# RearView: Secure Two-Stage Malicious Traffic Identification with Dynamic Relationship Awareness

## 0. 论文基础信息
| 项目 | 内容 |
|---|---|
| 原文标题 | RearView: Secure Two-Stage Malicious Traffic Identification with Dynamic Relationship Awareness |
| 中文标题 | unknown |
| 作者 | unknown |
| 年份 | 2026 |
| 会议/期刊 | TDSC |
| 研究方向 | encrypted traffic |
| 任务类型 | malicious traffic detection |
| 方法关键词 | 论文未明确说明 |
| 数据集 | UNSW-NB15, CrossAttack |
| 是否开源 | unknown |
| PDF | [[00-inbox/PDFs/2026-TDSC-RearView__Secure_Two-Stage_Malicious_Traffic_Identification_with_Dynamic_Relationship_Awareness.pdf]] |
| MinerU Markdown | [[02-parsed-markdown/2026-TDSC-RearView__Secure_Two-Stage_Malicious_Traffic_Identification_with_Dynamic_Relationship_Awareness]] |

## 1. 一句话总结

> RearView 将按服务划分的流统计用于评估可疑流的复核结果。

## 2. 摘要翻译
### 2.1 摘要原文
High-throughput enterprise networks face increasingly sophisticated cyber threats, making dependable and realtime malicious traffic detection a cornerstone of cyber security and operational resilience. Existing methods suffer from two critical flaws: lightweight intra-flow approaches lack servicespecific discrimination, leading to high false negatives against mimicry attacks; meanwhile, static graph-based inter-flow methods incur prohibitive latency and memory costs, failing to adapt to dynamic network environments. To address these issues, we propose RearView, a two-stage dynamic relationship-aware framework for real-time malicious traffic identification. First, it deploys service-personalized Variational Autoencoders (VAEs) to rapidly screen and filter out benign traffic. Second, for the remaining suspicious flows, RearView constructs dynamic session graphs and applies anomaly-weighted graph neural networks to uncover hidden inter-flow attack patterns. A streaming cache mechanism ensures this relational mining remains highly efficient and adaptable. Extensive evaluations on four benchmark datasets and one self-constructed CrossAttack dataset show that RearView achieves an average F1-score of 97.79%, outperforming stateof-the-art methods by 10.19% on average. It reduces the false positive rate by 4.99% and false negative rate by 34.44%, while attaining a significantly lower detection latency than contemporary methods of the same type, and exhibits robust resistance against mimicry and data pollution attacks.
### 2.2 中文译述

服务差异使全局异常分数容易产生误报，所有流都参与图计算又增加延迟。作者用服务级 VAE 粗筛候选，在可疑流上维护动态会话图，以异常权重聚合关系。摘要报告跨五套数据的平均 F1 为 97.79%，表 III 给出无监督场景的分类指标。

## 3. 方法动机

### 3.4 问题发现路径

服务差异使全局异常分数容易产生误报，所有流都参与图计算又增加延迟。由此要区分的实验条件见 [[graph-structure]]。

### 3.5 可检验问题

保留全部被粗筛排除的流后，二级图模型的增量有多大？

## 4. 方法设计

| 输入 | 处理 | 输出 |
| --- | --- | --- |
| 按服务划分的流统计 | 用服务级 VAE 粗筛候选，在可疑流上维护动态会话图，以异常权重聚合关系 | 可疑流的复核结果 |

## 5. 与其他方法对比

与 THEMIS 对照时分开统计门控漏检和候选内分类，固定首级留存再比较图结构增益。

## 6. 实验表现与优势

### 6.1 实验范围

CICIDS2017、ACIIoT2023、UNSW-NB15、CICAPT2024 及自建 CrossAttack。

### 6.5 关键结果

摘要报告跨五套数据的平均 F1 为 97.79%，表 III 给出无监督场景的分类指标。 [[00-inbox/PDFs/2026-TDSC-RearView__Secure_Two-Stage_Malicious_Traffic_Identification_with_Dynamic_Relationship_Awareness.pdf#page=9|p. 9]]。

### 6.7 局限性

首级误滤不能由第二级补救。

## 7. 学习与应用

产物线索为 unknown。本轮未运行论文代码。相关对照见 [[graph-structure]]。

## 8. 总结

首级误滤不能由第二级补救。与 THEMIS 对照时分开统计门控漏检和候选内分类，固定首级留存再比较图结构增益。

## 9. Obsidian 知识链接
- [[encrypted-traffic-analysis]]
- [[04-concepts/traffic-classification]]
- [[method-comparison-table]]

## 10. 证据记录

| 研究对象 | 来源 | 范围 |
| --- | --- | --- |
| RearView | [[00-inbox/PDFs/2026-TDSC-RearView__Secure_Two-Stage_Malicious_Traffic_Identification_with_Dynamic_Relationship_Awareness.pdf#page=9\|p. 9]] | CICIDS2017、ACIIoT2023、UNSW-NB15、CICAPT2024 及自建 CrossAttack。 |

## 11. 原始资料链接

[[00-inbox/PDFs/2026-TDSC-RearView__Secure_Two-Stage_Malicious_Traffic_Identification_with_Dynamic_Relationship_Awareness.pdf|PDF 原文]] · [[02-parsed-markdown/2026-TDSC-RearView__Secure_Two-Stage_Malicious_Traffic_Identification_with_Dynamic_Relationship_Awareness|解析稿]]

## 12. 后续问题

保留全部被粗筛排除的流后，二级图模型的增量有多大？ [[00-dashboard/targeted-review-20261228|专题对读]]

## 13. 抽取质量与证据核验
- MinerU 文本可能存在连字符断行、特殊符号替换、公式或表格结构丢失等问题；涉及方法细节、数值和专有名词的内容需回看 PDF。
- DOI、原文链接和代码字段已依据批次元数据及解析文本补入；未发现明确代码仓库时保留 `unknown`。
- 2026-12-28 核对本地原文。摘要层自报结果与表内工作点须分开引用。

## 2026-12-28　出版题录

[IEEE Transactions on Dependable and Secure Computing](https://doi.org/10.1109/TDSC.2026.3720570)，2026, 23(6), 12165–12180。

**相邻工作**　[[03-paper-notes/2026-TDSC-Behavioral_Evidence-Based_Hierarchical_Decision_Refinement_for_Encrypted_Malicious_Traffic_Classification_in_Decentralized_Data_Circulation|去中心化数据流通中基于行为证据的加密恶意流量分层决策]]。对读重点为粗筛候选与条件细分。
