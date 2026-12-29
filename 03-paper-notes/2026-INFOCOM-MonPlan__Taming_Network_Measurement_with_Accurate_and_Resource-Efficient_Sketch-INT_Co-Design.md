---
type: paper
title_original: "MonPlan: Taming Network Measurement with Accurate and Resource-Efficient Sketch-INT Co-Design"
title_cn: "MonPlan：草图与带内遥测协同的高效网络测量"
authors: ["Xiang Chen", "Linying Zheng", "Longlong Zhu", "Zedi Chen", "Qing Shu", "Jialu Tian", "Siqi Dong", "Qun Huang", "Jianshan Zhang", "Xuan Liu", "Haifeng Zhou", "Hongyan Liu", "Dong Zhang", "Chunming Wu"]
year: 2026
venue: "INFOCOM"
doi: "10.1109/INFOCOM59046.2026.11571604"
url: "https://doi.org/10.1109/INFOCOM59046.2026.11571604"
pdf: "00-inbox/PDFs/2026-INFOCOM-MonPlan__Taming_Network_Measurement_with_Accurate_and_Resource-Efficient_Sketch-INT_Co-Design.pdf"
mineru_md: "02-parsed-markdown/2026-INFOCOM-MonPlan__Taming_Network_Measurement_with_Accurate_and_Resource-Efficient_Sketch-INT_Co-Design.md"
status: processed
reading_level: L2
research_area: ["network measurement"]
task: [unknown]
method: ["sketch"]
dataset: [unknown]
code: unknown
legacy_code_reference: "https://github.com/p4lang/p4-applications/blob/"
relevance: medium
created: "2026-10-26"
updated: "2026-11-20"
paper_id: TP-00304
---

# MonPlan: Taming Network Measurement with Accurate and Resource-Efficient Sketch-INT Co-Design

## 0. 论文基础信息
|项目|内容|
|---|---|
|原文标题|MonPlan: Taming Network Measurement with Accurate and Resource-Efficient Sketch-INT Co-Design|
|作者|unknown|
|年份|2026|
|会议/期刊|INFOCOM|
|研究方向|network measurement|
|方法关键词|sketch|
|数据集|真实网络拓扑、九类管理应用和 12.8 Tbps 可编程交换机实现。|
|是否开源|unknown|

## 1. 一句话总结

> MonPlan 关注监测点与采集计划。

## 2. 摘要翻译
### 2.1 摘要原文
Network measurement is now a basic building block that supports network management applications to identify realtime events by measuring both large and small flows. However, existing techniques face the trade-off between high accuracy and resource efficiency: sketch-based techniques enjoy high accuracy and low resource consumption when measuring large flows but drop accuracy for small flows; in-band network telemetry (INT) measures every flow at the cost of high resource consumption. In this paper, we present MonPlan, a framework that utilizes both sketches and INT to measure large and small flows, respectively, offering both high measurement accuracy and resource efficiency. Unlike existing studies, our co-design is driven by two theoretical optimizations: (1) MonPlan adopts the near-optimal Lagrangian relaxation to solve the NP-hard selection of measurement points to deploy sketches and INT even when the routing information is unknown. (2) MonPlan estimates the worst-case rates of collecting measurement data. Its estimates support reinforcement learning to select paths without network congestions. We realize MonPlan on 12.8 Tbps programmable switches. With large-scale real-world topologies and nine network management applications, MonPlan provides 23∼95% higher accuracy and retains resource efficiency when compared with five types of existing techniques.
### 2.2 中文译述

路由信息不足时，监测点的选择影响测量精度，也影响回传拥塞。以拓扑、监测任务和设备预算为输入，联合调度 sketch 与带内遥测，用拉格朗日松弛处理选点，并估计测量数据回传上界，得到监测点与采集计划。

## 3. 方法动机

将选点方案和回传预算分开切换，观察管理任务误差能否在相同带宽下改善。

## 4. 方法设计

| 输入 | 处理 | 输出 |
| --- | --- | --- |
| 拓扑、监测任务和设备预算 | 联合调度 sketch 与带内遥测，用拉格朗日松弛处理选点，并估计测量数据回传上界 | 监测点与采集计划 |

## 5. 与其他方法对比

摘要报告相对五类已有技术的准确性改善为 23%–95%。交换机额定速率、应用误差与返回链路开销分开记录。

## 6. 实验表现与优势

### 6.1 评价材料与口径

真实网络拓扑、九类管理应用和 12.8 Tbps 可编程交换机实现。 [[00-inbox/PDFs/2026-INFOCOM-MonPlan__Taming_Network_Measurement_with_Accurate_and_Resource-Efficient_Sketch-INT_Co-Design.pdf#page=1|PDF 第 1 页]]。

### 6.7 局限性

分别改变路由已知程度、异常流量和预算。不同管理任务的查询误差无法合并成流量分类准确率。

## 7. 学习与应用

### 7.1 产物线索

unknown。原链接为参考文献中的 INT 文档，不作为本文代码。

### 7.2 复核入口

[[network-traffic-measurement]]。见 [[00-dashboard/targeted-review-20261228|本批对照表]]。

## 8. 总结

路由信息不足时，监测点的选择影响测量精度，也影响回传拥塞。联合调度 sketch 与带内遥测，用拉格朗日松弛处理选点，并估计测量数据回传上界。

## 9. Obsidian 知识链接
- [[04-concepts/traffic-classification]]
- [[method-comparison-table]]

## 10. 证据记录
|观点|依据|位置|
|---|---|---|
|MonPlan 的评价范围|真实网络拓扑、九类管理应用和 12.8 Tbps 可编程交换机实现。|[[00-inbox/PDFs/2026-INFOCOM-MonPlan__Taming_Network_Measurement_with_Accurate_and_Resource-Efficient_Sketch-INT_Co-Design.pdf#page=1\|PDF 第 1 页]]|

## 11. 原始资料链接
- PDF：[[00-inbox/PDFs/2026-INFOCOM-MonPlan__Taming_Network_Measurement_with_Accurate_and_Resource-Efficient_Sketch-INT_Co-Design.pdf|PDF 原文]]
- MinerU：[[02-parsed-markdown/2026-INFOCOM-MonPlan__Taming_Network_Measurement_with_Accurate_and_Resource-Efficient_Sketch-INT_Co-Design]]

## 12. 后续问题
- 分别改变路由已知程度、异常流量和预算。复查范围见 [[00-dashboard/targeted-review-20261228]]。

## 13. 抽取质量与证据核验
- MinerU 文本可能存在连字符断行、特殊符号替换、公式或表格结构丢失等问题；涉及方法细节、数值和专有名词的内容需回看 PDF。
- DOI、原文链接和代码字段已依据批次元数据及解析文本补入；未发现明确代码仓库时保留 `unknown`。
- 2026-12-28 根据本地 PDF 更新中文译述和实验范围。摘要汇总值与正文具体实验分列，未核实的材料不补值。
