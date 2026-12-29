---
type: paper
title_original: "SRViT: A Robust Online Encrypted Traffic Classification Based on Vision Transformer"
title_cn: "SRViT：基于视觉 Transformer 的鲁棒在线加密流量分类"
authors: ["Chang Liu", "Lei Han", "Zulong Diao", "Zheng Wu", "Xin He", "Weibei Fan", "Fu Xiao"]
year: 2026
venue: "TON"
doi: "10.1109/TON.2026.3699540"
url: "https://doi.org/10.1109/TON.2026.3699540"
pdf: "00-inbox/PDFs/2026-TON-SRViT__A_Robust_Online_Encrypted_Traffic_Classification_Based_on_Vision_Transformer.pdf"
mineru_md: "02-parsed-markdown/2026-TON-SRViT__A_Robust_Online_Encrypted_Traffic_Classification_Based_on_Vision_Transformer.md"
status: processed
reading_level: L2
research_area: ["encrypted traffic"]
task: ["traffic classification"]
method: ["unknown"]
dataset: ["ISCX, QUIC"]
code: "unknown"
relevance: medium
created: "2026-10-26"
updated: "2026-11-20"
paper_id: TP-00333
---

# SRViT: A Robust Online Encrypted Traffic Classification Based on Vision Transformer

## 0. 论文基础信息
| 项目 | 内容 |
|---|---|
| 原文标题 | SRViT: A Robust Online Encrypted Traffic Classification Based on Vision Transformer |
| 中文标题 | unknown |
| 作者 | unknown |
| 年份 | 2026 |
| 会议/期刊 | TON |
| 研究方向 | encrypted traffic |
| 任务类型 | traffic classification |
| 方法关键词 | 论文未明确说明 |
| 数据集 | ISCX, QUIC |
| 是否开源 | unknown |
| PDF | [[00-inbox/PDFs/2026-TON-SRViT__A_Robust_Online_Encrypted_Traffic_Classification_Based_on_Vision_Transformer.pdf]] |
| MinerU Markdown | [[02-parsed-markdown/2026-TON-SRViT__A_Robust_Online_Encrypted_Traffic_Classification_Based_on_Vision_Transformer]] |

## 1. 一句话总结

> SRViT 将多尺度流序列用于评估随时间更新的类别预测。

## 2. 摘要翻译
### 2.1 摘要原文
The dramatic rise in encrypted trafic brings huge challenges to traditional trafic classification methods. Deep learning-based trafic classification methods have been demonstrated to significantly improve performance. However, the following limitations remain: i) It is challenging to concurrently focus on both global and local information in trafic flows, resulting in the absence of important information. ii) The existing methods relying on temporal information sufer from low robustness in case of packet disordering or loss. iii) The use of multi-layer encryption and random routing in Tor technology poses more challenges for trafic identification. In this paper, we propose a novel ViT-based model for more accurate encrypted trafic classification, called SRViT to overcome the above challenges. Firstly, SRViT proposes a novel mechanism of multi-size patch division to learn comprehensive hidden knowledge and dependencies between packets. Secondly, we propose a selfattention operation with a relative position bias to learn the relative position relationship. After that, an incremental update mechanism is proposed to adapt to dynamic changes in the real trafic environment. At last, the comprehensive experiments on 5 real-world encrypted trafic datasets are carried out. The experimental results indicate that SRViT outperforms the stateof-the-art methods with an average accuracy improvement of 24.62% while keeping higher robustness and execution eficiency.
### 2.2 中文译述

流量在线变化会同时影响局部包间关系与已有模型的时效。作者通过相对位置偏置学习包间关系，使用增量更新适应变化。作者报告平均准确率改善 24.62%。未拆开更新与表示作用前，只能引用为整体方案比较。

## 3. 方法动机

### 3.4 问题发现路径

流量在线变化会同时影响局部包间关系与已有模型的时效。由此要区分的实验条件见 [[decision-or-representation]]。

### 3.5 可检验问题

若两组使用相同历史，增量更新还有多少额外收益？

## 4. 方法设计

| 输入 | 处理 | 输出 |
| --- | --- | --- |
| 多尺度流序列 | 通过相对位置偏置学习包间关系，使用增量更新适应变化 | 随时间更新的类别预测 |

## 5. 与其他方法对比

以是否采用多尺度表示和是否允许更新为两轴，保持更新所见标签一致。

## 6. 实验表现与优势

### 6.1 实验范围

五套数据，包括 USTC-TFC、ISCX-VPN 和 ISCX-Tor。

### 6.5 关键结果

作者报告平均准确率改善 24.62%。未拆开更新与表示作用前，只能引用为整体方案比较。 [[00-inbox/PDFs/2026-TON-SRViT__A_Robust_Online_Encrypted_Traffic_Classification_Based_on_Vision_Transformer.pdf#page=13|p. 13]]。

### 6.7 局限性

若更新读取额外目标数据，不能与冻结模型解释成同信息比较。

## 7. 学习与应用

产物线索为 unknown。本轮未运行论文代码。相关对照见 [[decision-or-representation]]。

## 8. 总结

若更新读取额外目标数据，不能与冻结模型解释成同信息比较。以是否采用多尺度表示和是否允许更新为两轴，保持更新所见标签一致。

## 9. Obsidian 知识链接
- [[encrypted-traffic-analysis]]
- [[04-concepts/traffic-classification]]
- [[method-comparison-table]]

## 10. 证据记录

| 研究对象 | 来源 | 范围 |
| --- | --- | --- |
| SRViT | [[00-inbox/PDFs/2026-TON-SRViT__A_Robust_Online_Encrypted_Traffic_Classification_Based_on_Vision_Transformer.pdf#page=13\|p. 13]] | 五套数据，包括 USTC-TFC、ISCX-VPN 和 ISCX-Tor。 |

## 11. 原始资料链接

[[00-inbox/PDFs/2026-TON-SRViT__A_Robust_Online_Encrypted_Traffic_Classification_Based_on_Vision_Transformer.pdf|PDF 原文]] · [[02-parsed-markdown/2026-TON-SRViT__A_Robust_Online_Encrypted_Traffic_Classification_Based_on_Vision_Transformer|解析稿]]

## 12. 后续问题

若两组使用相同历史，增量更新还有多少额外收益？ [[00-dashboard/targeted-review-20261228|专题对读]]

## 13. 抽取质量与证据核验
- MinerU 文本可能存在连字符断行、特殊符号替换、公式或表格结构丢失等问题；涉及方法细节、数值和专有名词的内容需回看 PDF。
- DOI、原文链接和代码字段已依据批次元数据及解析文本补入；未发现明确代码仓库时保留 `unknown`。
- 2026-12-28 核对本地原文。摘要层自报结果与表内工作点须分开引用。

**相邻工作**　[[03-paper-notes/2026-TDSC-Drift-Aware_Adaptive_Website_Fingerprinting|漂移感知的自适应网站指纹识别]]。对读重点为更新权限与时间留出。
