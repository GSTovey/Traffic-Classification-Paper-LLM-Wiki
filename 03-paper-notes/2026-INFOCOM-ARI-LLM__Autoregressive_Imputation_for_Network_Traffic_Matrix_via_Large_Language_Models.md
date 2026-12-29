---
type: paper
title_original: "ARI-LLM: Autoregressive Imputation for Network Traffic Matrix via Large Language Models"
title_cn: "ARI-LLM：基于大语言模型的网络流量矩阵自回归补全"
authors: ["Fenglin Yan", "Kaiwen Jiang", "Yan Qiao", "Meng Li", "Yuxuan Li", "Peng Yu", "Cuiying Feng"]
year: 2026
venue: "INFOCOM"
doi: "10.1109/INFOCOM59046.2026.11571176"
url: "https://doi.org/10.1109/INFOCOM59046.2026.11571176"
pdf: "00-inbox/PDFs/2026-INFOCOM-ARI-LLM__Autoregressive_Imputation_for_Network_Traffic_Matrix_via_Large_Language_Models.pdf"
mineru_md: "02-parsed-markdown/2026-INFOCOM-ARI-LLM__Autoregressive_Imputation_for_Network_Traffic_Matrix_via_Large_Language_Models.md"
status: processed
reading_level: L2
research_area: ["traffic matrix imputation"]
task: [unknown]
method: ["imputation"]
dataset: [unknown]
code: "https://github.com/JKevin17/ARI-LLM"
relevance: medium
created: "2026-10-26"
updated: "2026-11-20"
internal_citation_count: 1
citation_impact: 1.0
composite_weight: 0.85
citation_count_scope: "verified DOI or normalized complete titles in vault References; lower bound"
citation_count_verified: "2026-11-18"
paper_id: TP-00301
---

# ARI-LLM: Autoregressive Imputation for Network Traffic Matrix via Large Language Models

## 0. 论文基础信息
|项目|内容|
|---|---|
|原文标题|ARI-LLM: Autoregressive Imputation for Network Traffic Matrix via Large Language Models|
|作者|Fenglin Yan†‡, Kaiwen Jiang†‡, Yan Qiao,∗‡§∗∗ Meng Li∗‡§∗∗, Yuxuan Li¶, Peng Yu§, Cuiying Feng∥∗∗|
|年份|2026|
|会议/期刊|INFOCOM|
|研究方向|traffic matrix imputation|
|方法关键词|imputation|
|数据集|Abilene、GÉANT、WS-DREAM，作者按 8∶1∶1 划分。WS-DREAM 记录用户与服务间的吞吐量。|
|是否开源|unknown|

## 1. 一句话总结

> ARI-LLM 关注缺失位置的流量估计。

## 2. 摘要翻译
### 2.1 摘要原文
The Traffic Matrix (TM) plays a vital role in a wide range of network management tasks, yet monitoring complete TMs is prohibitively expensive. Recent efforts focus on recovering incomplete TMs via learning-based models by learning from historical TM snapshots. However, existing approaches often suffer from poor generalization and require frequent retraining when the network environment evolves—let alone unseen networks. In this paper, we propose a novel TM imputation framework, named ARI-LLM, based on Large Language Models (LLMs). Inspired by human-like cognitive process of coarse-tofine reasoning, our method incrementally refines the incomplete TM through a step-wise autoregressive mechanism, which is compatible with the pretraining paradigm of LLMs, endowing our model with powerful generalization and zero-shot capabilities. To ensure plug-and-play deployment across TM imputation tasks in dynamic environments, we craft a flow-aware tokenization scheme that supports scalable and topology-adaptive embeddings. Extensive experiments demonstrate that ARI-LLM significantly outperforms state-of-the-art methods on large-scale sparse TMs (over 90% missingness), reducing imputation error by up to 34.7%. It maintains strong performance whether given only limited TM knowledge (e.g., 20% observed flows, 5% training snapshots) or no prior knowledge at all on unseen networks.
### 2.2 中文译述

稀疏流量矩阵中，未观测的源宿对随网络规模改变。一次性补全难以直接迁移到不同拓扑。以部分可见的流量矩阵及掩码为输入，按流组织 token，用自回归方式逐轮补全，利用已有观测修正后续估计，得到缺失位置的流量估计。

## 3. 方法动机

在相同缺失率下，固定缺失形状后再比较逐轮补全和一次预测。把拓扑规模和观测流比例分开改变。

## 4. 方法设计

| 输入 | 处理 | 输出 |
| --- | --- | --- |
| 部分可见的流量矩阵及掩码 | 按流组织 token，用自回归方式逐轮补全，利用已有观测修正后续估计 | 缺失位置的流量估计 |

## 5. 与其他方法对比

CoSTCo、NTC、NTM、PetTC 等。正文分列 NMAE 与 NRMSE，WS-DREAM 的 NMAE 改善范围为 27.9%–34.7%。

## 6. 实验表现与优势

### 6.1 评价材料与口径

Abilene、GÉANT、WS-DREAM，作者按 8∶1∶1 划分。WS-DREAM 记录用户与服务间的吞吐量。 [[00-inbox/PDFs/2026-INFOCOM-ARI-LLM__Autoregressive_Imputation_for_Network_Traffic_Matrix_via_Large_Language_Models.pdf#page=7|PDF 第 7 页]]。

### 6.7 局限性

固定缺失位置与可见流比例，同时报告连续缺失和随机缺失。用户服务矩阵的改善不能直接外推到运营网 OD。

## 7. 学习与应用

### 7.1 产物线索

https://github.com/JKevin17/ARI-LLM（据主笔记记录，未复跑）

### 7.2 复核入口

[[network-traffic-measurement]]。见 [[00-dashboard/targeted-review-20261228|本批对照表]]。

## 8. 总结

稀疏流量矩阵中，未观测的源宿对随网络规模改变。按流组织 token，用自回归方式逐轮补全，利用已有观测修正后续估计。

## 9. Obsidian 知识链接
- [[04-concepts/traffic-classification]]
- [[method-comparison-table]]

## 10. 证据记录
|观点|依据|位置|
|---|---|---|
|ARI-LLM 的评价范围|Abilene、GÉANT、WS-DREAM，作者按 8∶1∶1 划分。WS-DREAM 记录用户与服务间的吞吐量。|[[00-inbox/PDFs/2026-INFOCOM-ARI-LLM__Autoregressive_Imputation_for_Network_Traffic_Matrix_via_Large_Language_Models.pdf#page=7\|PDF 第 7 页]]|

## 11. 原始资料链接
- PDF：[[00-inbox/PDFs/2026-INFOCOM-ARI-LLM__Autoregressive_Imputation_for_Network_Traffic_Matrix_via_Large_Language_Models.pdf|PDF 原文]]
- MinerU：[[02-parsed-markdown/2026-INFOCOM-ARI-LLM__Autoregressive_Imputation_for_Network_Traffic_Matrix_via_Large_Language_Models]]

## 12. 后续问题
- 固定缺失位置与可见流比例，同时报告连续缺失和随机缺失。复查范围见 [[00-dashboard/targeted-review-20261228]]。

## 13. 抽取质量与证据核验
- MinerU 文本可能存在连字符断行、特殊符号替换、公式或表格结构丢失等问题；涉及方法细节、数值和专有名词的内容需回看 PDF。
- DOI、原文链接和代码字段已依据批次元数据及解析文本补入；未发现明确代码仓库时保留 `unknown`。
- 2026-12-28 根据本地 PDF 更新中文译述和实验范围。摘要汇总值与正文具体实验分列，未核实的材料不补值。


## 2026-11-18　后续扩展

[[03-paper-notes/2026-TDSC-Trustworthy_Traffic_Analysis_via_Large_Language_Models|MPA-LLM]] 在 §I 与 §II-C 明确以前作 ARI-LLM 为起点。扩展增加阶段独立参数及插补、预测、异常检测的统一接口。比较时对照其表 V 的 GÉANT 与 WS-DREAM，并在同团队记录中标注结果依赖。
