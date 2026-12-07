---
type: paper
title_original: IPv6 Address Correlation Attacks on Encrypted Traffic via Self-Supervised Contrastive Learning
title_cn: 自监督对比学习下的 IPv6 临时地址可关联性评估
authors:
- Yang Li
- Longtao He
- Yong Wang
- Gaopeng Gou
- Chang Liu
- Tianyu Cui
- Yaochen Ren
- Gang Xiong
- Zhen Li
year: 2026
venue: TIFS
doi: 10.1109/tifs.2026.3757544
url: https://doi.org/10.1109/tifs.2026.3757544
pdf: ''
mineru_md: ''
status: processed
reading_level: L3
research_area:
- IPv6 地址轮换的隐私与可关联性评价
task:
- IPv6 地址轮换的隐私与可关联性评价
method:
- 跨期行为表征与标签效率分析
dataset:
- 作者复用的 IPv6 流量语料 D1–D5，2
- 492 用户、5
- 359 有标签地址
code: unknown
relevance: high
source_access: local-vault
extraction_scope: title-page
created: '2026-12-07'
updated: "2026-12-07"
---

# IPv6 Address Correlation Attacks on Encrypted Traffic via Self-Supervised Contrastive Learning

## 0. 论文基础信息

| 项目 | 内容 |
| --- | --- |
| 中文标题 | 自监督对比学习下的 IPv6 临时地址可关联性评估 |
| 作者 | Yang Li、Longtao He、Yong Wang、Gaopeng Gou、Chang Liu、Tianyu Cui、Yaochen Ren、Gang Xiong、Zhen Li |
| 发表 | TIFS 2026 · IEEE 接收稿，卷期以正式题录为准 |
| 研究方向 | IPv6 地址轮换的隐私与可关联性评价 |
| 方法 | 跨期行为表征与标签效率分析 |
| 数据 | 作者复用的 IPv6 流量语料 D1–D5，2、492 用户、5、359 有标签地址 |
| 产物 | 见 §7 |
| PDF | [出版版本](https://doi.org/10.1109/tifs.2026.3757544) |
| 解析稿 | 本地 MinerU 解析（首页题录及摘要，全文证据定位沿用 PDF） |

## 1. 一句话总结

> 6Falcon 在 D1 取 100 个标注 IPv6 地址适配、D5 测试时报告地址对 Recall 0.9134、F1 0.9201，真值依赖既有可标注子集。

## 2. 摘要翻译

### 2.1 摘要原文出处

[出版版本](https://doi.org/10.1109/tifs.2026.3757544)，PDF 第 1 页。 [出版题录](https://doi.org/10.1109/tifs.2026.3757544)

### 2.2 中文摘要译述

6Falcon 研究临时 IPv6 地址改变后行为信号是否仍具有连贯性，在少量身份标注与不同时间段条件下评价地址对可关联性。论文也通过降低握手信号可见性的对照衡量隐私防护影响。

## 3. 方法动机

地址标识变化能减少地址本身的追踪，流量行为变化的速度与地址轮换可能不同。§III–VI 将跨期可识别性与标注成本合成问题，并用少样本与持久标注可得性区分任务设定。

## 4. 方法设计

| 输入 | 处理 | 输出 | 目的 |
| --- | --- | --- | --- |
| 分析语料和历史身份参考 | 区分用于标签核对与用于预测的信号 | 时段和用户分组 | 控制评估来源 |
| 无标注行为观测与有限标签 | 比较自监督和监督的跨期关联表现 | 候选对的统计评价 | 量化可关联性和标注预算关系 |
| 减少可见握手信号后的对照 | 重测地址对识别 | 防护敏感性结果 | 判断可见字段对隐私表现的影响 |

### 机制与适用条件

方法把同一来源的行为一致性作为表征学习依据，并比较时间行为与上下文关系的消融。主结果的表现依赖被标注子集以及测试候选组成，不能从单一 F1 直接得到开放网络误关联率。§VII 的可见信号变化属于仿真式反事实。

## 5. 与其他方法对比

SiamHAN、6RIS 等监督关联方法和 AutoGCL 等图对比设置。对照的训练标签数、无标签预训练访问和候选集合应逐项报告。

## 6. 实验表现与优势

| 实验口径 | 说明 |
| --- | --- |
| 观测点 | 既有语料中的被动网络测量。文内 HTTP 或 TLS 持久标识只用于参考标注。 |
| 评价单位 | IPv6 临时地址候选对，标签为是否属于同一用户 |
| 可用输入 | TLS 加密流量的可观测行为，按临时地址或跨期样本归并。明文 HTTP 与 TLS 会话标识承担真值构造角色。 |
| 划分与访问条件 | 有监督方法用 D1–D3 训练，D4 验证，D5 测试；自监督管道在 D1 取有限标注做适配，D2–D5 用于留期评估。预训练语料访问见 §VI-A。 |
| 指标 | 地址对 Accuracy、Recall、F1 与测试候选规模的 ROC 对照 |

### 关键结果

| 条件 | 指标 | 作者报告 | 对照与说明 | 原文位置 |
| --- | --- | --- | --- | --- |
| D5，D1 使用 100 个标注地址适配 | Recall 与 F1 | 0.9134 / 0.9201 | 监督方法的训练标签访问不同 | PDF 第 9–10 页，§VI-A–B，Tables V–VI |
| D5，作者模拟握手信号可见性减少 | F1 | 两个条件 0.8577 和 0.8352，原始 0.9201 | 作者模拟而非协议部署 | PDF 第 13 页，§VII，Table VIII |

### 局限性

标签只覆盖观测地址的 0.92%，70% 源于 HTTP cookie、30% 来自 TLS 会话标识。此覆盖本身会选择可持续观察的用户群。验证这些去标识情形应区分时间留出、设备或主体留出、真实 ECH 部署效果和文内模拟。

## 7. 学习与应用

### 7.1 产物状态

当前证据下未确认可访问的复现产物。

### 7.2 复核与迁移

可在拥有明确授权的合成或去标识语料上，固定主体划分、候选分母和字段可见性，对照减少握手信息与增大地址轮换的隐私效果。以错误链接和残留关联为防护评价指标，保留未标注样本的状态。

## 8. 总结

地址隐私取决于轮换后的行为相似性与可见字段，也受身份真值覆盖方式影响。

## 9. Obsidian 知识链接

- [[04-concepts/anonymous-traffic-identification]]
- [[04-concepts/traffic-representation-learning]]
- [[05-methods/contrastive-learning]]
- [[05-methods/self-supervised-learning]]
- [[06-tasks/network-traffic-measurement]]
- [[07-surveys/survey-encrypted-traffic-analysis]]
- [[08-comparisons/method-comparison-table]]
- [[08-comparisons/dataset-comparison-table]]
- [[12-research-fronts/pretraining-necessity]]

## 10. 证据记录

| 作者报告 | 实验条件 | 原文位置 | 候选 ID |
| --- | --- | --- | --- |
| 0.9134 / 0.9201 | D5，D1 使用 100 个标注地址适配 | PDF 第 9–10 页，§VI-A–B，Tables V–VI | EV-20261207-0714 |

[[09-claims/proposition-index]] 的 `CLM-0714` 待签审。

## 11. 原始资料链接

- [出版版本](https://doi.org/10.1109/tifs.2026.3757544)
- 本地 MinerU 解析（首页题录及摘要，全文证据定位沿用 PDF）
- [DOI 题录](https://doi.org/10.1109/tifs.2026.3757544)

解析范围为首页题录及摘要，全文证据定位沿用 PDF。

## 12. 后续问题

在新的真实网络和主动同意的独立身份真值上，减少握手可见性之后的地址隐私改变量是否复现？

## 13. 写作叙事与故事线分析

由地址轮换仍可能留下行为一致性引出研究，用标注减少、跨期留出和字段模拟三组实验分别说明标签效益、泛化和防护条件。
