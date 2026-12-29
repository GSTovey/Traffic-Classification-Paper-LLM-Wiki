---
paper_id: TP-00359
type: paper
title_original: Large-Scale Measurement and Real-World Mitigation of Web Browser Fingerprinting in the Wild
title_cn: 野外浏览器指纹的大规模测量与实际缓解
authors:
- Tom Ritter
- Fatih Kilic
- Frederik Braun
- Elisa Luo
- Geoffrey M. Voelker
- Stefan Savage
- Christoph Kerschbaumer
year: 2026
venue: CCS
doi: 10.1145/3830454.3846585
url: https://doi.org/10.1145/3830454.3846585
pdf: 00-inbox/PDFs/2026-CCS-Large-Scale_Measurement_and_Real-World_Mitigation_of_Web_Browser_Fingerprinting_in_the_Wild.pdf
mineru_md: ''
status: processed
reading_level: L3
research_area:
- 浏览器指纹唯一性测量与防护评估
task:
- 浏览器指纹唯一性测量与防护评估
method:
- 人群遥测、去除单项信号与兼容性验证
dataset:
- 近 2500 万 Firefox Release 客户端的遥测
code: https://github.com/tomrittervg/fingerprinting_paper_artifacts/tree/main/rfp_paper_code
relevance: high
source_access: open-pdf
extraction_scope: full
created: '2026-12-07'
updated: '2026-12-08'
---

# Large-Scale Measurement and Real-World Mitigation of Web Browser Fingerprinting in the Wild

## 0. 论文基础信息

| 项目 | 内容 |
| --- | --- |
| 中文标题 | 野外浏览器指纹的大规模测量与实际缓解 |
| 作者 | Tom Ritter、Fatih Kilic、Frederik Braun、Elisa Luo、Geoffrey M. Voelker、Stefan Savage、Christoph Kerschbaumer |
| 发表 | CCS 2026 · ACM 正式版，CC BY 4.0 |
| 研究方向 | 浏览器指纹唯一性测量与防护评估 |
| 方法 | 人群遥测、去除单项信号与兼容性验证 |
| 数据 | 近 2500 万 Firefox Release 客户端的遥测 |
| 产物 | 公开可访问 |
| PDF | [[00-inbox/PDFs/2026-CCS-Large-Scale_Measurement_and_Real-World_Mitigation_of_Web_Browser_Fingerprinting_in_the_Wild.pdf\|PDF 原文]] |
| 解析稿 | 本地 MinerU 解析（全文） |

## 1. 一句话总结

> 按 Firefox 发布遥测和 Fingerprint Pro 模型，Firefox 143 对应防护把截面唯一客户端比例从约 75% 降至 46%。

## 2. 摘要翻译

### 2.1 摘要原文出处

[[00-inbox/PDFs/2026-CCS-Large-Scale_Measurement_and_Real-World_Mitigation_of_Web_Browser_Fingerprinting_in_the_Wild.pdf|PDF 原文]]，PDF 第 1 页。 [出版题录](https://doi.org/10.1145/3830454.3846585)

### 2.2 中文摘要译述

研究用大规模 Firefox 遥测检验少数浏览器特征及组合经由商业指纹模型造成的唯一性，再以移除单项测量和累积部署的结果选择防护。Firefox 143 对应阶段报告近 29 个百分点的唯一性下降，量值取决于指纹器和用户群。

## 3. 方法动机

小型自选样本容易高估唯一性，单项特征的高熵也未必转化为组合指纹的边际贡献。§3 由此转向同一人群的样本规模敏感性、OS 分层和去除测量对照，并以群组集中度补充 singleton 比例。

### 3.4 问题发现路径

从自选小样本和单项熵能否代表真实人群出发，§3 先查样本规模及 OS，继而以删除单项测量和群组结构检验总体唯一率。

### 3.5 科学假设形成

浏览器配置的组合效应决定唯一比例，同时记录单例和群组集中度可以识别不同的隐私变化。只观察高熵单项可能错过作用较大的组合。

Table 1 及 Fig. 1 查看分层基线，§3.5 的去单项对照用于估计边际成分，Fig. 4 比较累计防护阶段。Firefox 143 与其后实验阶段分别引用。

## 4. 方法设计

| 输入 | 处理 | 输出 | 目的 |
| --- | --- | --- | --- |
| 采集周期的遥测和 OS 组 | 按测量覆盖构造商业指纹器的近似模型 | 分组指纹 | 比较模型所见用户间差异 |
| 同一人群及特征子集 | 逐项去除和按防护阶段重算唯一性与 Simpson 指数 | 边际和累积效果 | 区分单项贡献与相互作用 |
| 候选浏览器防护 | 检查兼容性并比对发布阶段 | 部署效果和剩余信号 | 识别收益与网站功能的折衷 |

### 机制与适用条件

唯一性是落在大小为 1 的指纹群组的客户端比例。Simpson 指数回答随机两个客户端共享指纹的概率，能区分同一唯一比例下非唯一用户是落入少数大组还是许多小组。Single Measurement Removal 测试去掉特征后组合指纹的边际变化，用于选择实际防护对象。§4 将防护部署阶段与受控轨迹评价对应。

![[10-outputs/key-figures/images/2026-CCS-Large-Scale_Measurement_and_Real-World_Mitigation_of_Web_Browser_Finger__Figure__f5fc2ea4c913c453.jpg]]

图源为论文 Figure 4。

### 4.5 进一步复核

样本量变化会改变对同一真实分布的 singleton 估计。群组集中度度量两名随机客户端落入同组的概率，随群组大小而变。以这两项结合回访重识别来验收更有辨识力，但需要同一受试人群与防护配置。

## 5. 与其他方法对比

Akamai、Fingerprint Pro、Signifyd 是作者建立的三个商业指纹模型。按同样的 OS 和阶段对照，而非将不同服务的原始唯一率并成一个总体指标。

## 6. 实验表现与优势

| 实验口径 | 说明 |
| --- | --- |
| 观测点 | Firefox Release 中经政策约束的浏览器遥测，分操作系统分析。 |
| 评价单位 | 浏览器客户端及按相同指纹划分的群组 |
| 可用输入 | 133 项特征对应的 708 项浏览器测量，评估按三个商业指纹服务的模型计算。 |
| 划分与访问条件 | 2026-03-25 至 2026-04-16 的遥测周期。比较不同样本规模、OS 分层及防护阶段，保持同一人口基础做反事实对照。 |
| 指标 | 单例客户端占比、Simpson 群组指数、OS 分层与应用兼容性 |

### 关键结果

| 条件 | 指标 | 作者报告 | 对照与说明 | 原文位置 |
| --- | --- | --- | --- | --- |
| Firefox 143 对应部署阶段，Fingerprint Pro 模型 | 唯一比例 | 约 75% → 46% | 以所测 Firefox 用户群为分母 | PDF 第 9 页，§4.2，Fig. 4 |
| 累计后续防护阶段，Fingerprint Pro 和 Signifyd | 唯一比例 | Fingerprint Pro 约 75% → 44%，Signifyd 60.9% → 35.4% | 含实验性后续阶段 | PDF 第 9 页，§4.2，Fig. 4 |

### 局限性

每个设备在截面上唯一与跨时间还能被同一身份持续关联是两个待测量的问题。群组分布受遥测覆盖、OS 和人口规模影响，商业指纹模型是复现近似。Firefox 143 的 46% 与后续累积阶段的 44% 应按阶段引用。原始逐用户遥测的公开可用性未经确认。

## 7. 学习与应用

### 7.1 产物状态

防护评估分析代码，未见许可证。[作者产物](https://github.com/tomrittervg/fingerprinting_paper_artifacts/tree/main/rfp_paper_code)

### 7.2 复核与迁移

同一浏览器防护评估可同时记录截面唯一性、群组大小和纵向重识别，保留采样预算并按 OS 分层。将累计结果与一次去掉单项信号的对照并列，能辨别高熵特征是否确实驱动可追踪性。

## 8. 总结

同样的单例比例可以对应很不同的群组结构。以两项指标共同衡量防护，能够看出非唯一人群是否真正合并。

## 9. Obsidian 知识链接

- [[04-concepts/browser-fingerprinting]]
- [[04-concepts/website-fingerprinting-defense]]
- [[06-tasks/network-traffic-measurement]]
- [[07-surveys/survey-website-fingerprinting]]
- [[08-comparisons/method-comparison-table]]
- [[08-comparisons/dataset-comparison-table]]

### 9.6 跨论文关联

[[03-paper-notes/2026-CCS-When_Tracking_Learns__Learning-Based_Browser_Fingerprinting_Under_Anti-Fingerprinting_Defenses|LearnedFP]]、[[03-paper-notes/2026-TIFS-IPv6_Address_Correlation_Attacks_on_Encrypted_Traffic_via_Self-Supervised_Contrastive_Learning|6Falcon]]。具体比较见 [[09-claims/contradictions#2026-12-08　跨论文融合复核|实验条件与交叉证据]]。

## 10. 证据记录

| 作者报告 | 实验条件 | 原文位置 | 证据 ID |
| --- | --- | --- | --- |
| 约 75% → 46% | Firefox 143 对应部署阶段，Fingerprint Pro 模型 | PDF 第 9 页，§4.2，Fig. 4 | EV-20261207-0706 |

[[09-claims/proposition-index]] 的 `CLM-0706` 已于 2026-12-28 按原文条件签审。[[signoff-20261228|核验依据]]。

## 11. 原始资料链接

- [[00-inbox/PDFs/2026-CCS-Large-Scale_Measurement_and_Real-World_Mitigation_of_Web_Browser_Fingerprinting_in_the_Wild.pdf|PDF 原文]]
- 本地 MinerU 解析（全文）
- [DOI 题录](https://doi.org/10.1145/3830454.3846585)

解析范围为全文。

## 12. 后续问题

同一群体采用相同防护后，单例下降是否伴随着经同意的跨期重识别率下降？

## 13. 写作叙事与故事线分析

以大规模实测修正小样本直觉，从单项熵转向组合后的移除实验，再把测量结果对应到实际发布与兼容性。
