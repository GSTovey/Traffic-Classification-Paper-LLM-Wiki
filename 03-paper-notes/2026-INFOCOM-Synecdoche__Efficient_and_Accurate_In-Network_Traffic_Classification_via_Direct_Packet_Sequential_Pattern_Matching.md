---
type: paper
title_original: "Synecdoche: Efficient and Accurate In-Network Traffic Classification via Direct Packet Sequential Pattern Matching"
title_cn: "Synecdoche：基于直接包序列模式匹配的高效网内流量分类"
authors: ["Minyuan Xiao", "Yunchun Li", "Yuchen Zhao", "Tong Guan", "Mingyuan Xia", "Wei Li"]
year: 2026
venue: "INFOCOM"
doi: "10.1109/INFOCOM59046.2026.11571501"
url: "https://doi.org/10.1109/INFOCOM59046.2026.11571501"
pdf: "00-inbox/PDFs/2026-INFOCOM-Synecdoche__Efficient_and_Accurate_In-Network_Traffic_Classification_via_Direct_Packet_Sequential_Pattern_Matching.pdf"
mineru_md: "02-parsed-markdown/2026-INFOCOM-Synecdoche__Efficient_and_Accurate_In-Network_Traffic_Classification_via_Direct_Packet_Sequential_Pattern_Matching.md"
status: processed
reading_level: L2
research_area: ["traffic classification"]
task: [unknown]
method: ["unknown"]
dataset: [unknown]
code: "https://github.com/swampx/Synecdoche"
relevance: medium
created: "2026-10-26"
updated: "2026-11-20"
paper_id: TP-00308
---

# Synecdoche: Efficient and Accurate In-Network Traffic Classification via Direct Packet Sequential Pattern Matching

## 0. 论文基础信息
|项目|内容|
|---|---|
|原文标题|Synecdoche: Efficient and Accurate In-Network Traffic Classification via Direct Packet Sequential Pattern Matching|
|作者|Minyuan Xiao, Yunchun Li, Yuchen Zhao, Tong Guan, Mingyuan Xia, Wei Li\* Beihang University|
|年份|2026|
|会议/期刊|INFOCOM|
|研究方向|traffic classification|
|方法关键词|unknown|
|数据集|表 II 分列 Bot-IoT、ToN-IoT、CipherSpectrum-10 和 VisQUIC-10，表 IV 另报部署比较。|
|是否开源|unknown|

## 1. 一句话总结

> Synecdoche 关注在线流类别与资源消耗。

## 2. 摘要翻译
### 2.1 摘要原文
Traffic classification on programmable data plane holds great promise for line-rate processing, with methods evolving from per-packet to flow-level analysis for higher accuracy. However, a trade-off between accuracy and efficiency persists. Statistical feature-based methods align with hardware constraints but often exhibit limited accuracy, while online deep learning methods using packet sequential features achieve superior accuracy but require substantial computational resources. This paper presents Synecdoche, the first traffic classification framework that successfully deploys packet sequential features on a programmable data plane via pattern matching, achieving both high accuracy and efficiency. Our key insight is that discriminative information concentrates in short sub-sequences—termed Key Segments—that serve as compact traffic features for efficient data plane matching. Synecdoche employs an "offline discovery, online matching" paradigm: deep learning models automatically discover Key Segment patterns offline, which are then compiled into optimized table entries for direct data plane matching. Extensive experiments demonstrate Synecdoche's superior accuracy, improving F1-scores by up to 26.4% against statistical methods and 18.3% against online deep learning methods, while reducing latency by 13.0% and achieving 79.2% reduction in SRAM usage.
### 2.2 中文译述

交换机状态与时延预算限制了完整序列模型的部署。以带类别的流量片段为输入，离线寻找有判别力的短片段，把片段模式映射到数据面的匹配机制，得到在线流类别与资源消耗。

## 3. 方法动机

与 NetBeacon 和 Brain-on-Switch 按相同流容量比较，分别读宏观资源占用和每类 F1。

## 4. 方法设计

| 输入 | 处理 | 输出 |
| --- | --- | --- |
| 带类别的流量片段 | 离线寻找有判别力的短片段，把片段模式映射到数据面的匹配机制 | 在线流类别与资源消耗 |

## 5. 与其他方法对比

ToN-IoT 上 F1 为 0.793，NetBeacon 0.645、Brain-on-Switch 0.708。Bot-IoT 上本文 0.959，Brain-on-Switch 0.960。

## 6. 实验表现与优势

### 6.1 评价材料与口径

表 II 分列 Bot-IoT、ToN-IoT、CipherSpectrum-10 和 VisQUIC-10，表 IV 另报部署比较。 [[00-inbox/PDFs/2026-INFOCOM-Synecdoche__Efficient_and_Accurate_In-Network_Traffic_Classification_via_Direct_Packet_Sequential_Pattern_Matching.pdf#page=8|PDF 第 8 页]]。

### 6.7 局限性

保留近似持平及反向结果，分别量化首次匹配前等待、未匹配率和 SRAM 占用。

## 7. 学习与应用

### 7.1 产物线索

https://github.com/swampx/Synecdoche（据主笔记记录，未复跑）

### 7.2 复核入口

[[prefix-budget]]。见 [[00-dashboard/targeted-review-20261228|本批对照表]]。

## 8. 总结

交换机状态与时延预算限制了完整序列模型的部署。离线寻找有判别力的短片段，把片段模式映射到数据面的匹配机制。

## 9. Obsidian 知识链接
- [[04-concepts/traffic-classification]]
- [[method-comparison-table]]

## 10. 证据记录
|观点|依据|位置|
|---|---|---|
|Synecdoche 的评价范围|表 II 分列 Bot-IoT、ToN-IoT、CipherSpectrum-10 和 VisQUIC-10，表 IV 另报部署比较。|[[00-inbox/PDFs/2026-INFOCOM-Synecdoche__Efficient_and_Accurate_In-Network_Traffic_Classification_via_Direct_Packet_Sequential_Pattern_Matching.pdf#page=8\|PDF 第 8 页]]|

## 11. 原始资料链接
- PDF：[[00-inbox/PDFs/2026-INFOCOM-Synecdoche__Efficient_and_Accurate_In-Network_Traffic_Classification_via_Direct_Packet_Sequential_Pattern_Matching.pdf|PDF 原文]]
- MinerU：[[02-parsed-markdown/2026-INFOCOM-Synecdoche__Efficient_and_Accurate_In-Network_Traffic_Classification_via_Direct_Packet_Sequential_Pattern_Matching]]

## 12. 后续问题
- 保留近似持平及反向结果，分别量化首次匹配前等待、未匹配率和 SRAM 占用。复查范围见 [[00-dashboard/targeted-review-20261228]]。

## 13. 抽取质量与证据核验
- MinerU 文本可能存在连字符断行、特殊符号替换、公式或表格结构丢失等问题；涉及方法细节、数值和专有名词的内容需回看 PDF。
- DOI、原文链接和代码字段已依据批次元数据及解析文本补入；未发现明确代码仓库时保留 `unknown`。
- 2026-12-28 根据本地 PDF 更新中文译述和实验范围。摘要汇总值与正文具体实验分列，未核实的材料不补值。
