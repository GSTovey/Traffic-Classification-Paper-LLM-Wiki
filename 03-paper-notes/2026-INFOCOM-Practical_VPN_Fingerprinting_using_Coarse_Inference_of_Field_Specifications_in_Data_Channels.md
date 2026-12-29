---
type: paper
title_original: "Practical VPN Fingerprinting using Coarse Inference of Field Specifications in Data Channels"
title_cn: "基于数据通道字段粗粒度推断的 VPN 指纹识别"
authors: ["Taewook Kim", "Jinhwan Kim", "Sangmin Lee", "Yeongpil Cho"]
year: 2026
venue: "INFOCOM"
doi: "10.1109/INFOCOM59046.2026.11571535"
url: "https://doi.org/10.1109/INFOCOM59046.2026.11571535"
pdf: "00-inbox/PDFs/2026-INFOCOM-Practical_VPN_Fingerprinting_using_Coarse_Inference_of_Field_Specifications_in_Data_Channels.pdf"
mineru_md: "02-parsed-markdown/2026-INFOCOM-Practical_VPN_Fingerprinting_using_Coarse_Inference_of_Field_Specifications_in_Data_Channels.md"
status: processed
reading_level: L2
research_area: ["website fingerprinting"]
task: [unknown]
method: ["unknown"]
dataset: [unknown]
code: unknown
legacy_code_reference: "https://github.com/"
relevance: medium
created: "2026-10-26"
updated: "2026-11-20"
paper_id: TP-00307
---

# Practical VPN Fingerprinting using Coarse Inference of Field Specifications in Data Channels

## 0. 论文基础信息
|项目|内容|
|---|---|
|原文标题|Practical VPN Fingerprinting using Coarse Inference of Field Specifications in Data Channels|
|作者|Taewook Kim, Jinhwan Kim, Sangmin Lee, and Yeongpil Cho|
|年份|2026|
|会议/期刊|INFOCOM|
|研究方向|website fingerprinting|
|方法关键词|unknown|
|数据集|表 I 覆盖 VPN 与非 VPN，对照既有方法。|
|是否开源|unknown|

## 1. 一句话总结

> VPNSpotter 关注类别判定及不可区分条件。

## 2. 摘要翻译
### 2.1 摘要原文
VPN fingerprinting techniques are essential for network administrators to mitigate security threats arising from unauthorized or harmful VPN usage. Existing methods often rely on complex, protocol-specific signatures or computationally expensive AI models, limiting their practical applicability. In this paper, we introduce VPNSPOTTER, a practical VPN fingerprinting technique that infers coarse-grained field specifications from consistent data channel packets. VPNSPOTTER employs heuristic filtering to discard control channel packets and inconsistent packets caused by retransmission, segmentation, and aggregation. It then infers coarse-grained field specifications in a column-wise manner, categorizing fields into five predefined types. Evaluations on diverse VPN protocols—including mainstream, proprietary, and obfuscated variants—demonstrate that VPNSPOTTER accurately and efficiently identifies VPN traffic, outperforming prior signature-based and AI-based approaches.
### 2.2 中文译述

VPN 使用相似封装时，协议识别的边界受外层可见字段约束。以VPN 与非 VPN 的报文观测为输入，将可见结构归纳为粗粒度字段特征，分协议审查识别和混淆结果，得到类别判定及不可区分条件。

## 3. 方法动机

先按可见外层条件分组，再对照全部输入的拒判率与非 VPN 错报。保留可见信息不足的组。

## 4. 方法设计

| 输入 | 处理 | 输出 |
| --- | --- | --- |
| VPN 与非 VPN 的报文观测 | 将可见结构归纳为粗粒度字段特征，分协议审查识别和混淆结果 | 类别判定及不可区分条件 |

## 5. 与其他方法对比

论文分别报告 VPN 识别表现和非 VPN 误报。第 8 页指出，部分 TLS 封装与普通 TLS 共享外层结构，需保留该组结果。

## 6. 实验表现与优势

### 6.1 评价材料与口径

表 I 覆盖 VPN 与非 VPN，对照既有方法。 [[00-inbox/PDFs/2026-INFOCOM-Practical_VPN_Fingerprinting_using_Coarse_Inference_of_Field_Specifications_in_Data_Channels.pdf#page=8|PDF 第 8 页]]。

### 6.7 局限性

按所有输入计算覆盖，单列不可判定类别。只在可区分协议上统计会高估覆盖能力。

## 7. 学习与应用

### 7.1 产物线索

unknown

### 7.2 复核入口

[[cohort-retention]]。见 [[00-dashboard/targeted-review-20261228|本批对照表]]。

## 8. 总结

VPN 使用相似封装时，协议识别的边界受外层可见字段约束。将可见结构归纳为粗粒度字段特征，分协议审查识别和混淆结果。

## 9. Obsidian 知识链接
- [[04-concepts/traffic-classification]]
- [[method-comparison-table]]

## 10. 证据记录
|观点|依据|位置|
|---|---|---|
|VPNSpotter 的评价范围|表 I 覆盖 VPN 与非 VPN，对照既有方法。|[[00-inbox/PDFs/2026-INFOCOM-Practical_VPN_Fingerprinting_using_Coarse_Inference_of_Field_Specifications_in_Data_Channels.pdf#page=8\|PDF 第 8 页]]|

## 11. 原始资料链接
- PDF：[[00-inbox/PDFs/2026-INFOCOM-Practical_VPN_Fingerprinting_using_Coarse_Inference_of_Field_Specifications_in_Data_Channels.pdf|PDF 原文]]
- MinerU：[[02-parsed-markdown/2026-INFOCOM-Practical_VPN_Fingerprinting_using_Coarse_Inference_of_Field_Specifications_in_Data_Channels]]

## 12. 后续问题
- 按所有输入计算覆盖，单列不可判定类别。复查范围见 [[00-dashboard/targeted-review-20261228]]。

## 13. 抽取质量与证据核验
- MinerU 文本可能存在连字符断行、特殊符号替换、公式或表格结构丢失等问题；涉及方法细节、数值和专有名词的内容需回看 PDF。
- DOI、原文链接和代码字段已依据批次元数据及解析文本补入；未发现明确代码仓库时保留 `unknown`。
- 2026-12-28 根据本地 PDF 更新中文译述和实验范围。摘要汇总值与正文具体实验分列，未核实的材料不补值。
