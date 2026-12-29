---
paper_id: TP-00369
type: paper
title_original: Learning Invariant Website Fingerprints Across Heterogeneous Encrypted Proxy Environments
title_cn: 学习异构加密代理环境之间的不变网站指纹
authors:
- Jianfeng Li
- Yifei Gao
- Shujie Li
- Dongliang Wang
- Yixuan Liu
- Zheng Lin
- Xiaobo Ma
- Wei Wang
- Xiapu Luo
- Xiaohong Guan
year: 2026
venue: TON
doi: 10.1109/ton.2026.3753582
url: https://doi.org/10.1109/ton.2026.3753582
pdf: ''
mineru_md: ''
status: processed
reading_level: L3
research_area:
- 跨浏览器和代理的网站访问识别及隐私评估
task:
- 跨浏览器和代理的网站访问识别及隐私评估
method:
- 目标条件区分的迁移与域泛化
dataset:
- CE-450×6
code: documented-in-paper
relevance: high
source_access: local-vault
extraction_scope: full
created: '2026-12-07'
updated: '2026-12-08'
---

# Learning Invariant Website Fingerprints Across Heterogeneous Encrypted Proxy Environments

## 0. 论文基础信息

| 项目 | 内容 |
| --- | --- |
| 中文标题 | 学习异构加密代理环境之间的不变网站指纹 |
| 作者 | Jianfeng Li、Yifei Gao、Shujie Li、Dongliang Wang、Yixuan Liu、Zheng Lin、Xiaobo Ma、Wei Wang、Xiapu Luo、Xiaohong Guan |
| 发表 | TON 2026 · IEEE 卷内排版 PDF，Vol. 34，pp. 8205–8220 |
| 研究方向 | 跨浏览器和代理的网站访问识别及隐私评估 |
| 方法 | 目标条件区分的迁移与域泛化 |
| 数据 | CE-450×6 |
| 产物 | 公开可访问 |
| PDF | [出版版本](https://doi.org/10.1109/ton.2026.3753582) |
| 解析稿 | 本地 MinerU 解析（全文） |

## 1. 一句话总结

> X-EPRINT 在 CE-450×6 的目标环境完全留出实验中报告平均 F1 0.783，较该实验最强对照高 16.2%。

## 2. 摘要翻译

### 2.1 摘要原文出处

[出版版本](https://doi.org/10.1109/ton.2026.3753582)，PDF 第 1 页。 [出版题录](https://doi.org/10.1109/ton.2026.3753582)

### 2.2 中文摘要译述

X-EPRINT 研究浏览器和代理软件变化引起的网站指纹迁移问题。作者分别评估目标环境可识别时的特征稳定性和少样本适配，以及目标环境完全留出时的域泛化。三类结果对应不同的目标数据访问条件。

## 3. 方法动机

同一网站在不同浏览器和加密代理组合中会产生不同的连接行为，故原有同环境成绩不足以衡量隐私风险。§II 用目标环境可识别性定义两个任务，避免把少量目标标注和严格域外留出混写为一项泛化能力。

### 3.4 问题发现路径

§II 把跨环境性能下降与浏览器、代理组合导致的观测变化相连。论文将目标是否能辨认、是否提供目标站点样本分别设为可操控条件。

### 3.5 科学假设形成

在网站标签固定时，特征稳定性和源环境覆盖可支持留出域的识别。若允许有限目标标注，对该目标域的适配可带来额外增益。

Tables II–III 对应目标已知零样本，Table IV 对应 3/5/10-shot，Table VI 对应目标域留一。§V-C.2 的测试集选门限只可解释该段作者报告成绩。

## 4. 方法设计

| 输入 | 处理 | 输出 | 目的 |
| --- | --- | --- | --- |
| 分环境采集的网站访问 | 记录浏览器和代理组合与网站标签 | 源/目标环境样本 | 定义评估上的可访问数据 |
| 已知目标环境 | 对照跨环境稳定特征，以及预算内少量目标样本的适配 | 目标已知结果 | 分别度量零样本与少样本 |
| 未知留出环境 | 评估源域上的不变表示与类别原型 | 留一泛化结果 | 反映完全无目标样本条件 |

### 机制与适用条件

已知目标使用按环境变化选择的稳定特征与按收益选样，未知目标使用对抗域对齐和原型约束。消融 Table VII 用于判断两者在留出环境的贡献。前置用于选稳定特征的站点与最终求分站点需核对独立性。目标已知与不知的表示设计和划分均有差异，故跨设置点值不能单独归因到目标标签。

### 4.5 进一步复核

原文第 11 页 Table IV 在三样本设定给出各环境与平均值，第 13 页 Table VII 对留一目标的不同模块做消融。按环境已知、目标样本可用性、门限来源分别登记，才能把域泛化的性能差异与目标校准带来的改善区分开。

## 5. 与其他方法对比

CAWF 面向加密代理的流上下文，ERF、BRF 是文内按输入组合的对照，另有 TF、DF 和域适配/泛化基线。与 2024 CAWF 的问题设置和数据不同，题录与摘要相似来自共同研究对象。

## 6. 实验表现与优势

| 实验口径 | 说明 |
| --- | --- |
| 观测点 | 加密代理客户端与代理服务器之间的链路，真值构建辅以代理日志。 |
| 评价单位 | 一次网站访问的加密流量样本 |
| 可用输入 | 加密流的可观测形态及辅助连接归属，训练支持按浏览器和代理环境分组。 |
| 划分与访问条件 | 450 个网站、六种浏览器×代理组合，每站每环境 50 次，共 135,000 个计划/采集样本。目标已知分零样本与目标每站少样本。目标未知按环境留一，源环境用于训练，评估另有监控集合与背景网站划分。 |
| 指标 | 主要为平均 macro-F1，混合站点重采样实验另报 micro-F1 |

### 关键结果

| 条件 | 指标 | 作者报告 | 对照与说明 | 原文位置 |
| --- | --- | --- | --- | --- |
| 目标已知，零样本 | 平均 F1 | 0.719 | 较 ERF 高 58.4%（相对增幅） | PDF 第 10–11 页，§V-C.1，Tables II–III |
| 目标已知，每站三个目标样本 | 平均 F1 | 0.925 | 与零目标样本使用条件不同 | PDF 第 11 页，§V-C.2，Table IV |
| 目标未知、按环境留一 | 平均 F1 | 0.783 | 较最强对照高 16.2%（相对增幅） | PDF 第 13 页，§V-D，Table VI |

### 局限性

六种环境只覆盖作者测试的浏览器和代理实现。开放识别段 §V-C.2 写明按目标环境在相应测试集上选择门限，需在外推时另做独立校准。辅助代理日志用于真值和采集核对，评估时应说明其在每个阶段是否可见。表结果刻画网站访问，不能代替客户设备识别或 Tor 双侧流配对。

## 7. 学习与应用

### 7.1 产物状态

作者在 PDF 第 2–3 页列出项目仓库，已核对公开可访问。

### 7.2 复核与迁移

面向防护评估可固定访问标签、观测点、未监控背景及环境留出方式，再分别记录无目标访问、仅环境可识别、允许少样本三个条件。将环境偏移与背景基率单独变化，并用独立校准集核对误报，能检验迁移结果对真实环境控制的依赖。

## 8. 总结

跨环境识别应明确目标环境能否辨认、已知多少站点样本、以及测试数据是否用于选择阈值。

## 9. Obsidian 知识链接

- [[04-concepts/website-fingerprinting]]
- [[04-concepts/few-shot-traffic-learning]]
- [[04-concepts/encrypted-traffic-analysis]]
- [[06-tasks/website-fingerprinting]]
- [[07-surveys/survey-website-fingerprinting]]
- [[07-surveys/survey-few-shot-learning]]
- [[08-comparisons/method-comparison-table]]
- [[08-comparisons/dataset-comparison-table]]
- [[12-research-fronts/wf-attack-defense-limit]]

### 9.6 跨论文关联

[[03-paper-notes/2024-TON-Website_Fingerprinting_on_Encrypted_Proxies__A_Flow-Context-Aware_Approach_and_Countermeasures|CAWF]]、[[03-paper-notes/2026-CCS-Frequency-Domain_Mixing_Data_Augmentation_for_Malicious_Traffic_Detection|Frequency-Domain Mixing]]、[[03-paper-notes/2026-CCS-When_Tracking_Learns__Learning-Based_Browser_Fingerprinting_Under_Anti-Fingerprinting_Defenses|LearnedFP]]。具体比较见 [[09-claims/contradictions#2026-12-08　跨论文融合复核|实验条件与交叉证据]]。

## 10. 证据记录

| 作者报告 | 实验条件 | 原文位置 | 证据 ID |
| --- | --- | --- | --- |
| 0.783 | 目标未知、按环境留一 | PDF 第 13 页，§V-D，Table VI | EV-20261207-0705 |

[[09-claims/proposition-index]] 的 `CLM-0705` 已于 2026-12-28 按原文条件签审。[[signoff-20261228|核验依据]]。

## 11. 原始资料链接

- [出版版本](https://doi.org/10.1109/ton.2026.3753582)
- 本地 MinerU 解析（全文）
- [DOI 题录](https://doi.org/10.1109/ton.2026.3753582)

解析范围为全文。

## 12. 后续问题

使用单独校准折、另一采集日期与未见代理实现时，六环境基准上的排序能保持到什么程度？

## 13. 写作叙事与故事线分析

用同站点跨环境变化引出目标信息可用性，方法和实验沿两条路径同步展开。少量目标样本、目标环境识别和源环境多样性各有独立实验。
