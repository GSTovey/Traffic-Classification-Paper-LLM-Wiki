---
type: paper
title_original: "Fooling Multi-Tab Browsing: Few-Shot Website Fingerprinting Attacks and Lightweight Obfuscation Defenses"
title_cn: "多标签页浏览的少样本网站指纹与轻量混淆防御"
authors: ["Yuwen Qian", "Wenwen Meng", "Chuan Ma", "Ming Ding", "Biwen Chen", "Tao Xiang"]
year: 2026
venue: "TDSC"
doi: "10.1109/TDSC.2026.3722663"
url: "https://doi.org/10.1109/TDSC.2026.3722663"
pdf: "00-inbox/PDFs/2026-TDSC-Fooling_Multi-Tab_Browsing__Few-Shot_Website_Fingerprinting_Attacks_and_Lightweight_Obfuscation_Defenses.pdf"
mineru_md: "02-parsed-markdown/2026-TDSC-Fooling_Multi-Tab_Browsing__Few-Shot_Website_Fingerprinting_Attacks_and_Lightweight_Obfuscation_Defenses.md"
status: processed
reading_level: L2
research_area: ["traffic classification", "website fingerprinting"]
task: [unknown]
method: ["unknown"]
dataset: [unknown]
code: "https://github.com/WW-Meng/FMWF"
relevance: medium
created: "2026-10-26"
updated: "2026-12-28"
citation_status: "published"
citation_key: "qian2026fooling"
publication_checked: "2026-12-28"
publication_title: "Fooling Multi-Tab Browsing: Few-Shot Website Fingerprinting Attacks and Lightweight Obfuscation Defenses"
publication_container: "IEEE Transactions on Dependable and Secure Computing"
volume: "23"
issue: "6"
pages: "12364-12381"
paper_id: TP-00313
---

# Fooling Multi-Tab Browsing: Few-Shot Website Fingerprinting Attacks and Lightweight Obfuscation Defenses

## 0. 论文基础信息
|项目|内容|
|---|---|
|原文标题|Fooling Multi-Tab Browsing: Few-Shot Website Fingerprinting Attacks and Lightweight Obfuscation Defenses|
|作者|Yuwen Qian, Wenwen Meng, Chuan Ma, Senior Member, IEEE, Ming Ding, Senior Member, IEEE, Biwen Chen, Tao Xiang, Senior Member, IEEE,|
|年份|2026|
|会议/期刊|TDSC|
|研究方向|traffic classification, website fingerprinting|
|方法关键词|unknown|
|数据集|多标签访问，开放世界单列；对照含 ARES、TMWF 与 BAPM。|
|是否开源|unknown|

## 1. 一句话总结

> FMWF 与 TGTO 关注多标签预测及防护效果。

## 2. 摘要翻译
### 2.1 摘要原文
Website Fingerprinting (WF) enables passive adversaries to infer users’ browsing activity by analyzing encrypted traffic traces. While existing WF approaches have achieved remarkable success, they are often constrained to single-tab browsing scenarios or depend heavily on large-scale labeled datasets. These limitations reduce their applicability in dynamic and privacy-sensitive environments. To address these challenges, we introduce Few-shot Multi-tab Website Fingerprinting (FMWF), a novel attack framework that combines transfer learning with few-shot fine-tuning to classify traffic in multi-tab browsing scenarios. FMWF synthesizes multi-tab traffic patterns from easily available single-tab traces and requires only a small number of real multi-tab samples for fine-tuning. This design eliminates the need for extensive multi-tab training data while maintaining high classification accuracy. In parallel, we propose Template-Guided Traffic Obfuscation (TGTO), a lightweight yet robust defense mechanism that reshapes traffic to mislead fingerprinting models. TGTO consists of three core components: (1) a template library constructed from real traffic traces, (2) an efficient morphing module that applies trace transformations, and (3) an adaptive selection strategy that dynamically chooses templates based on real-time network conditions and adversarial feedback. Unlike conventional obfuscation strategies that depend on random padding or artificial delays that suffer from high overhead or limited adaptability, TGTO introduces template-driven obfuscation with minimal performance degradation. On average, it reduces WF attack accuracy by 60.84%, outperforming existing defenses by 36.53%. Meanwhile, in open-world settings, FMWF achieves an average accuracy improvement of 15.72% over stateof-the-art methods such as ARES (SP’23), TMWF (CCS’23), and BAPM (ACSAC’21). Code and datasets are available at https://github.com/WW-Meng/FMWF.
### 2.2 中文译述

真实多标签访问的标签成本和合成多标签轨迹的真实性同时制约评估。以单标签记录、合成轨迹、少量真实并发访问为输入，比较合成训练与真实微调，引入模板防护，分开度量分类效果和开销，得到多标签预测及防护效果。

## 3. 方法动机

将合成预训练的收益与真实并发微调的收益拆开，防护效果另附开销。

## 4. 方法设计

| 输入 | 处理 | 输出 |
| --- | --- | --- |
| 单标签记录、合成轨迹、少量真实并发访问 | 比较合成训练与真实微调，引入模板防护，分开度量分类效果和开销 | 多标签预测及防护效果 |

## 5. 与其他方法对比

摘要汇报开放世界的平均准确性改善 15.72%。同文另列防护效果。两类改善的分母不同。

## 6. 实验表现与优势

### 6.1 评价材料与口径

多标签访问，开放世界单列；对照含 ARES、TMWF 与 BAPM。 [[00-inbox/PDFs/2026-TDSC-Fooling_Multi-Tab_Browsing__Few-Shot_Website_Fingerprinting_Attacks_and_Lightweight_Obfuscation_Defenses.pdf#page=1|PDF 第 1 页]]。

### 6.7 局限性

将单标签来源、合成样本和实测并发分开留出。合成评估不能直接代表同客户端自然并发。

## 7. 学习与应用

### 7.1 产物线索

https://github.com/WW-Meng/FMWF（据主笔记记录，未复跑）

### 7.2 复核入口

[[vantage-pairing]]。见 [[00-dashboard/targeted-review-20261228|本批对照表]]。

## 8. 总结

真实多标签访问的标签成本和合成多标签轨迹的真实性同时制约评估。比较合成训练与真实微调，引入模板防护，分开度量分类效果和开销。

## 9. Obsidian 知识链接
- [[04-concepts/traffic-classification]]
- [[method-comparison-table]]

## 10. 证据记录
|观点|依据|位置|
|---|---|---|
|FMWF 与 TGTO 的评价范围|多标签访问，开放世界单列；对照含 ARES、TMWF 与 BAPM。|[[00-inbox/PDFs/2026-TDSC-Fooling_Multi-Tab_Browsing__Few-Shot_Website_Fingerprinting_Attacks_and_Lightweight_Obfuscation_Defenses.pdf#page=1\|PDF 第 1 页]]|

## 11. 原始资料链接
- PDF：[[00-inbox/PDFs/2026-TDSC-Fooling_Multi-Tab_Browsing__Few-Shot_Website_Fingerprinting_Attacks_and_Lightweight_Obfuscation_Defenses.pdf|PDF 原文]]
- MinerU：[[02-parsed-markdown/2026-TDSC-Fooling_Multi-Tab_Browsing__Few-Shot_Website_Fingerprinting_Attacks_and_Lightweight_Obfuscation_Defenses]]

## 12. 后续问题
- 将单标签来源、合成样本和实测并发分开留出。复查范围见 [[00-dashboard/targeted-review-20261228]]。

## 13. 抽取质量与证据核验
- MinerU 文本可能存在连字符断行、特殊符号替换、公式或表格结构丢失等问题；涉及方法细节、数值和专有名词的内容需回看 PDF。
- DOI、原文链接和代码字段已依据批次元数据及解析文本补入；未发现明确代码仓库时保留 `unknown`。
- 2026-12-28 根据本地 PDF 更新中文译述和实验范围。摘要汇总值与正文具体实验分列，未核实的材料不补值。

## 2026-12-28　出版题录

[IEEE Transactions on Dependable and Secure Computing](https://doi.org/10.1109/TDSC.2026.3722663)，2026, 23(6), 12364–12381。
