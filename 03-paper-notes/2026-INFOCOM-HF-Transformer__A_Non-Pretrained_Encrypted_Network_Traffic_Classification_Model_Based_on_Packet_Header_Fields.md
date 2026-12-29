---
type: paper
title_original: "HF-Transformer: A Non-Pretrained Encrypted Network Traffic Classification Model Based on Packet Header Fields"
title_cn: "HF-Transformer：基于包头字段的免预训练加密流量分类"
authors: ["Zhenzhen Yan", "Lizhi Peng", "Peiqiang Liu", "Yingshuo Bao", "Bo Yang"]
year: 2026
venue: "INFOCOM"
doi: "10.1109/INFOCOM59046.2026.11571583"
url: "https://doi.org/10.1109/INFOCOM59046.2026.11571583"
pdf: "00-inbox/PDFs/2026-INFOCOM-HF-Transformer__A_Non-Pretrained_Encrypted_Network_Traffic_Classification_Model_Based_on_Packet_Header_Fields.pdf"
mineru_md: "02-parsed-markdown/2026-INFOCOM-HF-Transformer__A_Non-Pretrained_Encrypted_Network_Traffic_Classification_Model_Based_on_Packet_Header_Fields.md"
status: processed
reading_level: L3
research_area: ["traffic classification"]
task: [unknown]
method: ["Transformer"]
dataset: [unknown]
code: "unknown"
relevance: medium
created: "2026-10-26"
updated: "2026-11-20"
paper_id: TP-00303
---

# HF-Transformer: A Non-Pretrained Encrypted Network Traffic Classification Model Based on Packet Header Fields

## 0. 论文基础信息
|项目|内容|
|---|---|
|原文标题|HF-Transformer: A Non-Pretrained Encrypted Network Traffic Classification Model Based on Packet Header Fields|
|作者|Zhenzhen Yan1,\*, Lizhi Peng2,3, Peiqiang Liu1, Yingshuo Bao4, and Bo Yang2,3|
|年份|2026|
|会议/期刊|INFOCOM|
|研究方向|traffic classification|
|方法关键词|Transformer|
|数据集|表 III 包含 ISCX、CSTNET-TLS1.3 和 USTC-TFC。表 IV 另列三组流媒体相关任务，标签空间不同。|
|是否开源|unknown|

## 1. 一句话总结

> HF-Transformer 关注任务类别。

## 2. 摘要翻译
### 2.1 摘要原文
Network traffic classification, aiming to classify network traffic into distinct management groups, plays an indispensable role in network monitoring, QoS, and intrusion detection. The widespread of encryption techniques applied to networks has made accurate traffic classification increasingly challenging. In recent years, raw traffic data as input to deep learning models has been widely adopted due to its high classification accuracy and low reliance on human-engineered features. Yet, a critical challenge remains: different bytes within a packet carry varying levels of discriminative information, and no consensus exists on the optimal representation unit for model input. In this paper, deep analysis of encrypted network traffic data is conducted, and our studies show that as the input to deep learning models, (1) byte-level representation outperforms bit-level encoding; (2) unigram byte features surpass the other ’n’-gram variants (halfgram, bigram, and trigram); (3) packet header bytes are significantly more discriminative than payload bytes, especially in highly encrypted datasets; and (4) certain header fields exhibit higher informativeness. Based on these findings, we propose HF-Transformer, a lightweight, non-pretrained model that leverages optimal header fields for classification. Evaluated across six datasets, HF-Transformer achieves up to 6.04% higher F1-score than SOTA alternatives, demonstrating its efficacy for encrypted traffic classification.
### 2.2 中文译述

把整段流量作为等价的字节序列，会同时改变字段可见性和编码成本。论文先比较字节粒度和包头内不同位置，再设计免预训练分类器。以IP 总长、TTL 与 TCP 序列号、确认号、窗口等所选字段为输入，以单字节为基本单位编码所选字段，交给监督训练的 Transformer 学习表示，得到任务类别。

## 3. 方法动机

固定字段后比较有无预训练，固定训练方式后比较字段组。两组实验各自回答一个问题。

### 3.4 问题发现路径

原文先在相同任务内改变输入单位，接着将注意力缩小到包头和字段。这让选择编码单位与选择字段成为两项可以独立检验的假设。

### 3.5 科学假设形成

保留高判别力包头字段可能以更低输入成本完成任务。替代解释是某些字段编码了连接身份。若在连接与设备双重留出后优势消失，原有字段排序不能外推。

## 4. 方法设计

| 输入 | 处理 | 输出 |
| --- | --- | --- |
| IP 总长、TTL 与 TCP 序列号、确认号、窗口等所选字段 | 以单字节为基本单位编码所选字段，交给监督训练的 Transformer 学习表示 | 任务类别 |

### 4.3 模块与信息边界

第 5–6 页将包组织为 burst，文中设置 k+l=100，保留选定的包头字节，十六进制 unigram 前加入分类标记。最终读取序列级表示。复现时要分别检查包上限和 token 截断后哪些字段真正可见。

## 5. 与其他方法对比

CSTNET-TLS1.3 上 HF-Transformer 的 F1 为 0.9150，ET-BERT 0.8006、YaTC 0.8546。HF-Transformer 同一组的 AC 为 0.9148。

## 6. 实验表现与优势

### 6.1 评价材料与口径

表 III 包含 ISCX、CSTNET-TLS1.3 和 USTC-TFC。表 IV 另列三组流媒体相关任务，标签空间不同。 [[00-inbox/PDFs/2026-INFOCOM-HF-Transformer__A_Non-Pretrained_Encrypted_Network_Traffic_Classification_Model_Based_on_Packet_Header_Fields.pdf#page=8|PDF 第 8 页]]。

### 6.7 局限性

序列号与确认号也可能关联同一连接。需在同流隔离后分别遮蔽这些字段，再测试跨设备泛化。该表不足以估计预训练的独立作用。

## 7. 学习与应用

### 7.1 产物线索

unknown

### 7.2 复核入口

[[field-visibility]]。参照 [[03-paper-notes/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification|Sweet Danger]] [[00-inbox/PDFs/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification.pdf#page=10|p. 10]] 的条件对读。

## 8. 总结

把整段流量作为等价的字节序列，会同时改变字段可见性和编码成本。以单字节为基本单位编码所选字段，交给监督训练的 Transformer 学习表示。

## 9. Obsidian 知识链接
- [[04-concepts/traffic-classification]]
- [[method-comparison-table]]

## 10. 证据记录
|观点|依据|位置|
|---|---|---|
|HF-Transformer 的评价范围|表 III 包含 ISCX、CSTNET-TLS1.3 和 USTC-TFC。表 IV 另列三组流媒体相关任务，标签空间不同。|[[00-inbox/PDFs/2026-INFOCOM-HF-Transformer__A_Non-Pretrained_Encrypted_Network_Traffic_Classification_Model_Based_on_Packet_Header_Fields.pdf#page=8\|PDF 第 8 页]]|

## 11. 原始资料链接
- PDF：[[00-inbox/PDFs/2026-INFOCOM-HF-Transformer__A_Non-Pretrained_Encrypted_Network_Traffic_Classification_Model_Based_on_Packet_Header_Fields.pdf|PDF 原文]]
- MinerU：[[02-parsed-markdown/2026-INFOCOM-HF-Transformer__A_Non-Pretrained_Encrypted_Network_Traffic_Classification_Model_Based_on_Packet_Header_Fields]]

## 12. 后续问题
- 序列号与确认号也可能关联同一连接。复查范围见 [[00-dashboard/targeted-review-20261228]]。

## 13. 写作叙事与故事线分析

作者按输入单位、字段位置、监督模型、六组任务的顺序收窄问题。表 III 提供端到端对照，图 4–5 才对应字段选择。与 Sweet Danger 对读时先检查 TCP 标识字段，再判断是否需要预训练。

### 原文核对说明
- MinerU 文本可能存在连字符断行、特殊符号替换、公式或表格结构丢失等问题；涉及方法细节、数值和专有名词的内容需回看 PDF。
- DOI、原文链接和代码字段已依据批次元数据及解析文本补入；未发现明确代码仓库时保留 `unknown`。
- 2026-12-28 根据本地 PDF 更新中文译述和实验范围。摘要汇总值与正文具体实验分列，未核实的材料不补值。

## 2026-12-28　跨论文机制对读

以下为复核建议，比较范围以链接的原表为准。

- **浅层与包头监督**。[[03-paper-notes/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification|Sweet Danger]] [[00-inbox/PDFs/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification.pdf#page=11|p. 11]] 与 本篇 [[00-inbox/PDFs/2026-INFOCOM-HF-Transformer__A_Non-Pretrained_Encrypted_Network_Traffic_Classification_Model_Based_on_Packet_Header_Fields.pdf#page=8|p. 8]]。分类器和输入两项一起改变。先复刻同一标签映射、IP 处理和字节预算，再换编码器。 [[field-visibility]]

[[13-datasets/ustc-tfc|USTC-TFC 2016 的协议组成]] · [[13-datasets/cstnet-tls13|CSTNET-TLS 1.3 与 TLS-120]] · [[09-claims/mechanism-comparisons|机制对读索引]]
