---
type: paper
title_original: "PacketLoom: A Unified Preprocessing Framework for Multi-Modal Network Traffic Analysis"
title_cn: "PacketLoom：多模态网络流量分析的统一预处理框架"
authors: ["Long Li", "Guanping Liang", "Sudan Li", "Biao Han", "Xiaoyan Wang"]
year: 2026
venue: "INFOCOM"
doi: "10.1109/INFOCOM59046.2026.11571397"
url: "https://doi.org/10.1109/INFOCOM59046.2026.11571397"
pdf: "00-inbox/PDFs/2026-INFOCOM-PacketLoom__A_Unified_Preprocessing_Framework_for_Multi-Modal_Network_Traffic_Analysis.pdf"
mineru_md: "02-parsed-markdown/2026-INFOCOM-PacketLoom__A_Unified_Preprocessing_Framework_for_Multi-Modal_Network_Traffic_Analysis.md"
status: processed
reading_level: L1
research_area: ["unknown"]
task: [unknown]
method: ["unknown"]
dataset: [unknown]
code: "unknown"
relevance: medium
created: "2026-10-26"
updated: "2026-11-20"
paper_id: TP-00306
---

# PacketLoom: A Unified Preprocessing Framework for Multi-Modal Network Traffic Analysis

## 0. 论文基础信息
|项目|内容|
|---|---|
|原文标题|PacketLoom: A Unified Preprocessing Framework for Multi-Modal Network Traffic Analysis|
|作者|Long Li1, Guanping Liang1, Sudan Li2, Biao Han1,\*, Xiaoyan Wang3|
|年份|2026|
|会议/期刊|INFOCOM|
|研究方向|unknown|
|方法关键词|unknown|
|数据集|Service-level 子集，ET-BERT 与 YaTC 分别代表序列和空间处理。|
|是否开源|unknown|

## 1. 一句话总结

> PacketLoom 关注顺序和空间模型所需输入及工程开销。

## 2. 摘要翻译
### 2.1 摘要原文
The rise of foundation models in network traffic analysis (NTA) has exposed a critical weakness in data engineering: the preprocessing workflow is severely fragmented. Current practices suffer from an “engineering gap” where tools are isolated by modality, logic is hard-coded into fragile scripts, and iteration is slowed by inefficient caching. To address this, we propose PacketLoom, a unified framework built on a decoupled definitionexecution architecture. Instead of complex scripts, PacketLoom uses a declarative orchestrator to define pipelines, paired with a polymorphic stack that handles multi-modal data uniformly. A specialized transient-resident runtime further optimizes resource usage, enabling rapid experimentation. Evaluations on the ISCX-VPN dataset show that PacketLoom improves downstream model performance (+1.14% F1 for sequential tasks) while reducing code volume by 87.5% and cutting I/O overhead by 16.3× (in spatial tasks).
### 2.2 中文译述

不同表示各自维护预处理脚本，修改一次样本定义会改变缓存和可比样本集合。以ISCX-VPN Service 级数据与声明式预处理配置为输入，分离处理定义与执行，按表示类型调度转换器并复用中间结果，得到顺序和空间模型所需输入及工程开销。

## 3. 方法动机

同一分组清单下对齐输入张量。检查缓存命中率和模型随机性是否能解释性能差值。

## 4. 方法设计

| 输入 | 处理 | 输出 |
| --- | --- | --- |
| ISCX-VPN Service 级数据与声明式预处理配置 | 分离处理定义与执行，按表示类型调度转换器并复用中间结果 | 顺序和空间模型所需输入及工程开销 |

## 5. 与其他方法对比

表 II 的 ET-BERT F1 从 90.22% 到 91.36%，变化 1.14 个百分点。表 III 报代码量。摘要的 16.3 倍 I/O 差异属于空间任务。

## 6. 实验表现与优势

### 6.1 评价材料与口径

Service-level 子集，ET-BERT 与 YaTC 分别代表序列和空间处理。 [[00-inbox/PDFs/2026-INFOCOM-PacketLoom__A_Unified_Preprocessing_Framework_for_Multi-Modal_Network_Traffic_Analysis.pdf#page=5|PDF 第 5 页]]。

### 6.7 局限性

固定原始样本 ID、缓存冷热、切分与训练种子，分别测预处理和模型训练。代码简化不能直接解释 F1 变化。

## 7. 学习与应用

### 7.1 产物线索

unknown

### 7.2 复核入口

[[iscx-vpn]]。见 [[00-dashboard/targeted-review-20261228|本批对照表]]。

## 8. 总结

不同表示各自维护预处理脚本，修改一次样本定义会改变缓存和可比样本集合。分离处理定义与执行，按表示类型调度转换器并复用中间结果。

## 9. Obsidian 知识链接
- [[04-concepts/traffic-classification]]
- [[method-comparison-table]]

## 10. 证据记录
|观点|依据|位置|
|---|---|---|
|PacketLoom 的评价范围|Service-level 子集，ET-BERT 与 YaTC 分别代表序列和空间处理。|[[00-inbox/PDFs/2026-INFOCOM-PacketLoom__A_Unified_Preprocessing_Framework_for_Multi-Modal_Network_Traffic_Analysis.pdf#page=5\|PDF 第 5 页]]|

## 11. 原始资料链接
- PDF：[[00-inbox/PDFs/2026-INFOCOM-PacketLoom__A_Unified_Preprocessing_Framework_for_Multi-Modal_Network_Traffic_Analysis.pdf|PDF 原文]]
- MinerU：[[02-parsed-markdown/2026-INFOCOM-PacketLoom__A_Unified_Preprocessing_Framework_for_Multi-Modal_Network_Traffic_Analysis]]

## 12. 后续问题
- 固定原始样本 ID、缓存冷热、切分与训练种子，分别测预处理和模型训练。复查范围见 [[00-dashboard/targeted-review-20261228]]。

## 13. 抽取质量与证据核验
- MinerU 文本可能存在连字符断行、特殊符号替换、公式或表格结构丢失等问题；涉及方法细节、数值和专有名词的内容需回看 PDF。
- DOI、原文链接和代码字段已依据批次元数据及解析文本补入；未发现明确代码仓库时保留 `unknown`。
- 2026-12-28 根据本地 PDF 更新中文译述和实验范围。摘要汇总值与正文具体实验分列，未核实的材料不补值。

## 2026-12-28　跨论文机制对读

以下为复核建议，比较范围以链接的原表为准。

- **输入构造与复现**。[[03-paper-notes/2025-ICNP-BTRFormer__Hierarchical_Learning_of_Encrypted_Traffic_Using_a_Masked_Autoencoder_with_Block-Based_Traffic_Representation|BTRFormer]] [[00-inbox/PDFs/2025-ICNP-BTRFormer__Hierarchical_Learning_of_Encrypted_Traffic_Using_a_Masked_Autoencoder_with_Block-Based_Traffic_Representation.pdf#page=4|p. 4]] 与 本篇 [[00-inbox/PDFs/2026-INFOCOM-PacketLoom__A_Unified_Preprocessing_Framework_for_Multi-Modal_Network_Traffic_Analysis.pdf#page=5|p. 5]]。分块布局和预处理工程改变不同环节。复现须记录实际输出张量、原始字节范围和样本留存。 [[token-coverage]]

[[13-datasets/iscx-vpn|ISCX-VPN 2016 的服务、应用和隧道标签]] · [[09-claims/mechanism-comparisons|机制对读索引]]
