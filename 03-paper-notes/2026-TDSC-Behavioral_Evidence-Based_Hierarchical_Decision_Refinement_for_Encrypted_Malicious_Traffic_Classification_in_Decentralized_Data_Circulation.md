---
type: paper
title_original: "Behavioral Evidence-Based Hierarchical Decision Refinement for Encrypted Malicious Traffic Classification in Decentralized Data Circulation"
title_cn: "去中心化数据流通中基于行为证据的加密恶意流量分层决策"
authors: ["Mengyu Wang", "Chengxiang Si", "Zijian Zhang", "Yi Zhao", "Peishuai Sun", "Weixuan Mao", "Wei Liang"]
year: 2026
venue: "TDSC"
doi: "10.1109/TDSC.2026.3731286"
url: "https://doi.org/10.1109/TDSC.2026.3731286"
pdf: "00-inbox/PDFs/2026-TDSC-Behavioral_Evidence-Based_Hierarchical_Decision_Refinement_for_Encrypted_Malicious_Traffic_Classification_in_Decentralized_Data_Circulation.pdf"
mineru_md: "02-parsed-markdown/2026-TDSC-Behavioral_Evidence-Based_Hierarchical_Decision_Refinement_for_Encrypted_Malicious_Traffic_Classification_in_Decentralized_Data_Circulation.md"
status: processed
reading_level: L2
research_area: ["traffic classification"]
task: [unknown]
method: ["unknown"]
dataset: [unknown]
code: "unknown"
relevance: medium
created: "2026-10-26"
updated: "2026-12-28"
citation_status: "early_access"
citation_key: "wang2026behavioral"
publication_checked: "2026-12-28"
publication_title: "Behavioral Evidence-Based Hierarchical Decision Refinement for Encrypted Malicious Traffic Classification in Decentralized Data Circulation"
publication_container: "IEEE Transactions on Dependable and Secure Computing"
pages: "1-16"
paper_id: TP-00311
---

# Behavioral Evidence-Based Hierarchical Decision Refinement for Encrypted Malicious Traffic Classification in Decentralized Data Circulation

## 0. 论文基础信息
|项目|内容|
|---|---|
|原文标题|Behavioral Evidence-Based Hierarchical Decision Refinement for Encrypted Malicious Traffic Classification in Decentralized Data Circulation|
|作者|Mengyu Wang, Chengxiang Si, Zijian Zhang, Senior Member, IEEE, Yi Zhao, Member, IEEE, Peishuai Sun, Weixuan Mao, Wei Liang|
|年份|2026|
|会议/期刊|TDSC|
|研究方向|traffic classification|
|方法关键词|unknown|
|数据集|公开基准与企业 BAI-Net26 分列。|
|是否开源|unknown|

## 1. 一句话总结

> THEMIS 关注粗类、选择性子类及未决。

## 2. 摘要翻译
### 2.1 摘要原文
Ubiquitous encryption protects privacy in decentralized data circulation but also obscures malicious behavior, leaving distributed enterprise nodes largely dependent on flowlevel metadata and statistical context. Existing flat classifiers place benign traffic and all malicious subtypes in a single label space, although evidence sufficient for malicious screening may still be inadequate for fine-grained attribution. To address this mismatch, we propose THEMIS, a payload-free hierarchical framework built on a unified behavior-oriented representation and coordinated two-stage inference. The normalized uncertainty entropy (NUE) feature family captures directional imbalance, temporal irregularity, statistical fluctuation, and interaction disorder from observable flow statistics. Stage-I filters malicious candidates from benign-dominated traffic, while Stage-II performs conditional subtype attribution using pseudo-label self-training and confusion-triggered local experts. A multi-criteria release rule further combines confidence, normalized posterior entropy, and top-two margin, producing a subtype label only when the refined posterior is sufficiently concentrated and separated from competing classes. Experiments on five public datasets and the enterprise-oriented BAI-Net26 dataset achieve Weighted-F1 scores of at least 0.9974 across all datasets and a Macro-F1 of 0.9873 on BAI-Net26, demonstrating the effectiveness of combining behavioral representation, staged inference, local refinement, and selective subtype release.
### 2.2 中文译述

企业网络中能判断恶意的样本未必支持细分类。强制释放子类会把粗筛信心误当作归因信心。以不含载荷的流统计与方向、时序和交互不确定性为输入，先筛恶意候选，再用伪标签和局部专家细化混淆子类，综合置信度、熵和前两类分差决定是否给出细类，得到粗类、选择性子类及未决。

## 3. 方法动机

与扁平多分类和强制子类输出分别比较，检查局部细化对错报与未决的影响。

## 4. 方法设计

| 输入 | 处理 | 输出 |
| --- | --- | --- |
| 不含载荷的流统计与方向、时序和交互不确定性 | 先筛恶意候选，再用伪标签和局部专家细化混淆子类，综合置信度、熵和前两类分差决定是否给出细类 | 粗类、选择性子类及未决 |

## 5. 与其他方法对比

BAI-Net26 的 macro-F1 为 0.9873 ± 0.0055。另报 weighted-F1，受类别支持度影响。

## 6. 实验表现与优势

### 6.1 评价材料与口径

公开基准与企业 BAI-Net26 分列。 [[00-inbox/PDFs/2026-TDSC-Behavioral_Evidence-Based_Hierarchical_Decision_Refinement_for_Encrypted_Malicious_Traffic_Classification_in_Decentralized_Data_Circulation.pdf#page=9|PDF 第 9 页]]。

### 6.7 局限性

固定粗筛候选，分别比较始终释放、按置信度释放和组合准则。同步报告整体漏检、已释放错误及未决比例。

## 7. 学习与应用

### 7.1 产物线索

unknown

### 7.2 复核入口

[[cohort-retention]]。见 [[00-dashboard/targeted-review-20261228|本批对照表]]。

## 8. 总结

企业网络中能判断恶意的样本未必支持细分类。先筛恶意候选，再用伪标签和局部专家细化混淆子类，综合置信度、熵和前两类分差决定是否给出细类。

## 9. Obsidian 知识链接
- [[04-concepts/traffic-classification]]
- [[method-comparison-table]]

## 10. 证据记录
|观点|依据|位置|
|---|---|---|
|THEMIS 的评价范围|公开基准与企业 BAI-Net26 分列。|[[00-inbox/PDFs/2026-TDSC-Behavioral_Evidence-Based_Hierarchical_Decision_Refinement_for_Encrypted_Malicious_Traffic_Classification_in_Decentralized_Data_Circulation.pdf#page=9\|PDF 第 9 页]]|

## 11. 原始资料链接
- PDF：[[00-inbox/PDFs/2026-TDSC-Behavioral_Evidence-Based_Hierarchical_Decision_Refinement_for_Encrypted_Malicious_Traffic_Classification_in_Decentralized_Data_Circulation.pdf|PDF 原文]]
- MinerU：[[02-parsed-markdown/2026-TDSC-Behavioral_Evidence-Based_Hierarchical_Decision_Refinement_for_Encrypted_Malicious_Traffic_Classification_in_Decentralized_Data_Circulation]]

## 12. 后续问题
- 固定粗筛候选，分别比较始终释放、按置信度释放和组合准则。复查范围见 [[00-dashboard/targeted-review-20261228]]。

## 13. 抽取质量与证据核验
- MinerU 文本可能存在连字符断行、特殊符号替换、公式或表格结构丢失等问题；涉及方法细节、数值和专有名词的内容需回看 PDF。
- DOI、原文链接和代码字段已依据批次元数据及解析文本补入；未发现明确代码仓库时保留 `unknown`。
- 2026-12-28 根据本地 PDF 更新中文译述和实验范围。摘要汇总值与正文具体实验分列，未核实的材料不补值。

## 2026-12-28　出版题录

[IEEE Transactions on Dependable and Secure Computing](https://doi.org/10.1109/TDSC.2026.3731286)，2026, 1–16, Early Access。

**相邻工作**　[[03-paper-notes/2026-TDSC-RearView__Secure_Two-Stage_Malicious_Traffic_Identification_with_Dynamic_Relationship_Awareness|RearView：基于动态关系感知的两阶段恶意流量识别]]。对读重点为粗筛候选与条件细分。
