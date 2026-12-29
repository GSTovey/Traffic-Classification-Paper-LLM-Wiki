---
type: paper
title_original: "Is the Data Really Noisy? Rethinking Traffic Filtering for Encrypted Traffic Classification"
title_cn: "数据真的有噪声吗？重新审视加密流量分类中的流量过滤"
authors: ["Chungang Lin", "Weiyao Zhang", "Meng Shen", "Yilong Jiang", "Tianyu Zuo", "Haitong Luo", "Yequan Wang", "Xuying Meng", "Yujun Zhang"]
year: 2026
venue: "TDSC"
doi: "10.1109/TDSC.2026.3725472"
url: "https://doi.org/10.1109/TDSC.2026.3725472"
pdf: "00-inbox/PDFs/2026-TDSC-Is_the_Data_Really_Noisy_Rethinking_Traffic_Filtering_for_Encrypted_Traffic_Classification.pdf"
mineru_md: "02-parsed-markdown/2026-TDSC-Is_the_Data_Really_Noisy_Rethinking_Traffic_Filtering_for_Encrypted_Traffic_Classification.md"
status: processed
reading_level: L2
research_area: ["traffic classification"]
task: [unknown]
method: ["unknown"]
dataset: [unknown]
code: "https://github.com/lincgcg/TraCare-ICT"
relevance: medium
created: "2026-10-26"
updated: "2026-12-28"
citation_status: "published"
citation_key: "lin2026data"
publication_checked: "2026-12-28"
publication_title: "Is the Data Really Noisy? Rethinking Traffic Filtering for Encrypted Traffic Classification"
publication_container: "IEEE Transactions on Dependable and Secure Computing"
volume: "23"
issue: "6"
pages: "12607-12624"
paper_id: TP-00316
---

# Is the Data Really Noisy? Rethinking Traffic Filtering for Encrypted Traffic Classification

## 0. 论文基础信息
|项目|内容|
|---|---|
|原文标题|Is the Data Really Noisy? Rethinking Traffic Filtering for Encrypted Traffic Classification|
|作者|Chungang Lin, Weiyao Zhang, Meng Shen, Yilong Jiang, Tianyu Zuo, Haitong Luo Yequan Wang, Xuying Meng, and Yujun Zhang|
|年份|2026|
|会议/期刊|TDSC|
|研究方向|traffic classification|
|方法关键词|unknown|
|数据集|表 I–II 包括类别级过滤设置，正文涉及 USTC-TFC 等任务。|
|是否开源|unknown|

## 1. 一句话总结

> TraCare 关注细粒度分类及过滤敏感性。

## 2. 摘要翻译
### 2.1 摘要原文
Encrypted traffic classification, which is essential for network security, has long relied on traffic filtering as a preprocessing routine to eliminate disturbances from noisy data. While such filtering—often based on coarse criteria (e.g., protocol, length)—has become a de facto choice, its insufficiently understood impact renders the resulting performance improvements questionable. This paper aims to understand and mitigate the impact of traffic filtering for encrypted traffic classification. Through a comprehensive study covering phase, category, and strategy perspectives, we demonstrate the broadly negative impact of traffic filtering. In particular, although traffic filtering appears to improve overall classification performance, it simultaneously causes severe performance degradation on numerous (>35%) traffic categories—a trade-off observed across diverse filtering strategies. We further reveal that the primary cause lies in data-driven factors, including the compromise of traffic fidelity and the inevitable removal of valuable data. To mitigate the negative impact of traffic filtering, we explore the filtering-free framework for encrypted traffic classification and present TraCare, which enhances model understanding of noisy data rather than filtering it. Specifically, TraCare enhances the model’s understanding of task-specific and general traffic by capturing behavioral relevance through an activity-aware enhancement module and a self-built general traffic corpus, respectively. Extensive experiments demonstrate the effectiveness of the filtering-free framework, with TraCare achieving up to 11.37% relative improvement in fine-grained classification performance and reducing the negative impacts across different traffic categories by 87% to 94%. Moreover, TraCare demonstrates high deployment feasibility, requiring 90% fewer labels and achieving 6.82 times faster traffic classification. The code and corpus are available at https://github.com/lincgcg/TraCare-ICT.
### 2.2 中文译述

短流与通用协议既可能稀释标签，也可能提供任务信息。训练和测试采用不同过滤规则时，数据组成随之改变。以活动相关流、通用流量和相应标签为输入，将训练与测试是否过滤交叉成四格，再通过活动增强和通用流语料建模上下文，得到细粒度分类及过滤敏感性。

## 3. 方法动机

比较仅训练过滤、仅测试过滤、都过滤和都不过滤，逐类检查覆盖与错误。

## 4. 方法设计

| 输入 | 处理 | 输出 |
| --- | --- | --- |
| 活动相关流、通用流量和相应标签 | 将训练与测试是否过滤交叉成四格，再通过活动增强和通用流语料建模上下文 | 细粒度分类及过滤敏感性 |

## 5. 与其他方法对比

训练和测试仅一侧过滤时可观察到退化。作者给出的 11.37% 为细粒度结果的最高相对改善，不能作全任务平均。

## 6. 实验表现与优势

### 6.1 评价材料与口径

表 I–II 包括类别级过滤设置，正文涉及 USTC-TFC 等任务。 [[00-inbox/PDFs/2026-TDSC-Is_the_Data_Really_Noisy_Rethinking_Traffic_Filtering_for_Encrypted_Traffic_Classification.pdf#page=4|PDF 第 4 页]]。

### 6.7 局限性

同一原始测试集报告全部合格活动、过滤后留存和共同子集结果。保留流级划分的解释范围。

## 7. 学习与应用

### 7.1 产物线索

https://github.com/lincgcg/TraCare-ICT（据主笔记记录，未复跑）

### 7.2 复核入口

[[cohort-retention]]。见 [[00-dashboard/targeted-review-20261228|本批对照表]]。

## 8. 总结

短流与通用协议既可能稀释标签，也可能提供任务信息。将训练与测试是否过滤交叉成四格，再通过活动增强和通用流语料建模上下文。

## 9. Obsidian 知识链接
- [[04-concepts/traffic-classification]]
- [[method-comparison-table]]

## 10. 证据记录
|观点|依据|位置|
|---|---|---|
|TraCare 的评价范围|表 I–II 包括类别级过滤设置，正文涉及 USTC-TFC 等任务。|[[00-inbox/PDFs/2026-TDSC-Is_the_Data_Really_Noisy_Rethinking_Traffic_Filtering_for_Encrypted_Traffic_Classification.pdf#page=4\|PDF 第 4 页]]|

## 11. 原始资料链接
- PDF：[[00-inbox/PDFs/2026-TDSC-Is_the_Data_Really_Noisy_Rethinking_Traffic_Filtering_for_Encrypted_Traffic_Classification.pdf|PDF 原文]]
- MinerU：[[02-parsed-markdown/2026-TDSC-Is_the_Data_Really_Noisy_Rethinking_Traffic_Filtering_for_Encrypted_Traffic_Classification]]

## 12. 后续问题
- 同一原始测试集报告全部合格活动、过滤后留存和共同子集结果。复查范围见 [[00-dashboard/targeted-review-20261228]]。

## 13. 抽取质量与证据核验
- MinerU 文本可能存在连字符断行、特殊符号替换、公式或表格结构丢失等问题；涉及方法细节、数值和专有名词的内容需回看 PDF。
- DOI、原文链接和代码字段已依据批次元数据及解析文本补入；未发现明确代码仓库时保留 `unknown`。
- 2026-12-28 根据本地 PDF 更新中文译述和实验范围。摘要汇总值与正文具体实验分列，未核实的材料不补值。

## 2026-12-28　出版题录

[IEEE Transactions on Dependable and Secure Computing](https://doi.org/10.1109/TDSC.2026.3725472)，2026, 23(6), 12607–12624。

## 2026-12-28　跨论文机制对读

以下为复核建议，比较范围以链接的原表为准。

- **过滤与样本选择**。[[03-paper-notes/2026-USENIX-Tracegram__Framing_Trace-Level_Traffic_Analysis_with_Temporally-Aware_Multiple_Instance_Learning|Tracegram]] [[00-inbox/PDFs/2026-USENIX-Tracegram__Framing_Trace-Level_Traffic_Analysis_with_Temporally-Aware_Multiple_Instance_Learning.pdf#page=11|p. 11]] 与 本篇 [[00-inbox/PDFs/2026-TDSC-Is_the_Data_Really_Noisy_Rethinking_Traffic_Filtering_for_Encrypted_Traffic_Classification.pdf#page=4|p. 4]]。移除输入字段和移除整条流的干预单位不同。把保留率、原始活动数和共同样本分数并列。 [[cohort-retention]]

[[14-evaluation-protocols/cohort-retention|样本过滤、可见性与分母]] · [[15-features/flow-statistics|流统计与有效观测期]] · [[09-claims/mechanism-comparisons|机制对读索引]]

**相邻工作**　[[03-paper-notes/2026-TON-Fighting_the_Enemy_Within__Traffic_Semantics-Driven_Framework_Against_Noisy_Labels_for_Robust_Traffic_Classification|面向噪声标签的流量语义驱动鲁棒分类框架]]。对读重点为标签纠错和样本过滤。
