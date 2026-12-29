---
type: paper
title_original: "Automated Construction of High-Quality Initial Seed Corpus for Network Protocol Fuzzing"
title_cn: "网络协议模糊测试初始种子语料的自动构建"
authors: ["Weicheng Lin", "Laile Xi", "Yaowen Zheng", "Shenghao Lin", "Jiaxing Cheng", "Zhen Wang", "Shizhao Tian", "Yubo Li", "Tianheng Qu", "Hongsong Zhu"]
year: 2026
venue: "INFOCOM"
doi: "10.1109/INFOCOM59046.2026.11571235"
url: "https://doi.org/10.1109/INFOCOM59046.2026.11571235"
pdf: "00-inbox/PDFs/2026-INFOCOM-Automated_Construction_of_High-Quality_Initial_Seed_Corpus_for_Network_Protocol_Fuzzing.pdf"
mineru_md: "02-parsed-markdown/2026-INFOCOM-Automated_Construction_of_High-Quality_Initial_Seed_Corpus_for_Network_Protocol_Fuzzing.md"
status: processed
reading_level: L2
research_area: ["protocol fuzzing"]
task: [unknown]
method: ["fuzzing"]
dataset: [unknown]
code: "unknown"
relevance: medium
created: "2026-10-26"
updated: "2026-11-20"
paper_id: TP-00302
---

# Automated Construction of High-Quality Initial Seed Corpus for Network Protocol Fuzzing

## 0. 论文基础信息
|项目|内容|
|---|---|
|原文标题|Automated Construction of High-Quality Initial Seed Corpus for Network Protocol Fuzzing|
|作者|2 School of Cyber Security, University of Chinese Academy of Sciences, Beijing, China|
|年份|2026|
|会议/期刊|INFOCOM|
|研究方向|protocol fuzzing|
|方法关键词|fuzzing|
|数据集|论文的十二协议评估，样本构造效率与覆盖结果在表 II、III 分列。|
|是否开源|unknown|

## 1. 一句话总结

> AutoSeeder 关注状态、迁移和代码覆盖的汇总结果。

## 2. 摘要翻译
### 2.1 摘要原文
Network protocols are foundational to modern communication systems, making vulnerability discovery critical. Stateful protocol fuzzers have been widely adopted due to their high efficiency and low false positives. However, they heavily depend on the quality of the initial seed corpus. Unfortunately, these seeds are typically handcrafted, limited in quantity, and often exercise only shallow protocol behaviors. In this paper, we present AutoSeeder, the first automated framework for constructing high-quality initial seed corpus tailored to stateful protocol fuzzing. Its core idea is to combine lightweight analysis of protocol source code with large language models to get state-handling logic and guide the generation of syntactically valid initial seeds that can reach deeper protocol states. Evaluation on twelve widely-used protocols shows that AutoSeeder can quickly construct a high-quality initial seed corpus, compared with four baselines, resulting in average improvements of 51.95% in state coverage, 152.6% in state transition coverage and 42.51% in code coverage. In addition, AutoSeeder is compatible with three state representation schemes to enhance the performance of the base fuzzers, including AFLNET, StateAFL, and NSFuzz. When integrated with AFLNET, AutoSeeder also discovers seven previously unknown bugs.
### 2.2 中文译述

协议测试的初始样本来源不同，初始覆盖与长时间测试能力容易混为一个指标。以十二个协议的评估材料和初始测试语料为输入，比较作者方案与四组基线的语料准备成本及覆盖指标，得到状态、迁移和代码覆盖的汇总结果。

## 3. 方法动机

统一初始语料大小和评估时间。覆盖增量必须按协议分组统计，避免样本规模主导平均数。

## 4. 方法设计

| 输入 | 处理 | 输出 |
| --- | --- | --- |
| 十二个协议的评估材料和初始测试语料 | 比较作者方案与四组基线的语料准备成本及覆盖指标 | 状态、迁移和代码覆盖的汇总结果 |

## 5. 与其他方法对比

摘要报告相对基线的平均状态覆盖改善 51.95%，代码覆盖改善 42.51%。覆盖类型的分母不同。

## 6. 实验表现与优势

### 6.1 评价材料与口径

论文的十二协议评估，样本构造效率与覆盖结果在表 II、III 分列。 [[00-inbox/PDFs/2026-INFOCOM-Automated_Construction_of_High-Quality_Initial_Seed_Corpus_for_Network_Protocol_Fuzzing.pdf#page=1|PDF 第 1 页]]。

### 6.7 局限性

复核各协议的预算和聚合权重，分别报告准备成本与评测时间。覆盖率不能直接解释为系统安全性。

## 7. 学习与应用

### 7.1 产物线索

unknown

### 7.2 复核入口

[[matched-ablation]]。见 [[00-dashboard/targeted-review-20261228|本批对照表]]。

## 8. 总结

协议测试的初始样本来源不同，初始覆盖与长时间测试能力容易混为一个指标。比较作者方案与四组基线的语料准备成本及覆盖指标。

## 9. Obsidian 知识链接
- [[04-concepts/traffic-classification]]
- [[method-comparison-table]]

## 10. 证据记录
|观点|依据|位置|
|---|---|---|
|AutoSeeder 的评价范围|论文的十二协议评估，样本构造效率与覆盖结果在表 II、III 分列。|[[00-inbox/PDFs/2026-INFOCOM-Automated_Construction_of_High-Quality_Initial_Seed_Corpus_for_Network_Protocol_Fuzzing.pdf#page=1\|PDF 第 1 页]]|

## 11. 原始资料链接
- PDF：[[00-inbox/PDFs/2026-INFOCOM-Automated_Construction_of_High-Quality_Initial_Seed_Corpus_for_Network_Protocol_Fuzzing.pdf|PDF 原文]]
- MinerU：[[02-parsed-markdown/2026-INFOCOM-Automated_Construction_of_High-Quality_Initial_Seed_Corpus_for_Network_Protocol_Fuzzing]]

## 12. 后续问题
- 复核各协议的预算和聚合权重，分别报告准备成本与评测时间。复查范围见 [[00-dashboard/targeted-review-20261228]]。

## 13. 抽取质量与证据核验
- MinerU 文本可能存在连字符断行、特殊符号替换、公式或表格结构丢失等问题；涉及方法细节、数值和专有名词的内容需回看 PDF。
- DOI、原文链接和代码字段已依据批次元数据及解析文本补入；未发现明确代码仓库时保留 `unknown`。
- 2026-12-28 根据本地 PDF 更新中文译述和实验范围。摘要汇总值与正文具体实验分列，未核实的材料不补值。
