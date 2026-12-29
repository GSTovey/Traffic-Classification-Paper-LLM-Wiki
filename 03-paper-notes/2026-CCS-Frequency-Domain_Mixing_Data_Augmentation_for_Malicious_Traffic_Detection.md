---
paper_id: TP-00358
type: paper
title_original: Frequency-Domain Mixing Data Augmentation for Malicious Traffic Detection
title_cn: 面向恶意流量检测的频域混合数据增强
authors:
- Yuhao Yan
- Bo Lang
- Xiangyu Li
year: 2026
venue: CCS
doi: 10.1145/3830454.3846642
url: https://doi.org/10.1145/3830454.3846642
pdf: 00-inbox/PDFs/2026-CCS-Frequency-Domain_Mixing_Data_Augmentation_for_Malicious_Traffic_Detection.pdf
mineru_md: ''
status: processed
reading_level: L3
research_area:
- 跨分布恶意流量二分类
task:
- 跨分布恶意流量二分类
method:
- 频域混合与跨类线性增强
dataset:
- CIRA-CIC-DoHBrw2020
- CIC-IDS2017
- CSE-CIC-IDS2018
- MAWILab
- CSD 私有流量
code: unknown
relevance: high
source_access: open-pdf
extraction_scope: full
created: '2026-12-07'
updated: '2026-12-08'
---

# Frequency-Domain Mixing Data Augmentation for Malicious Traffic Detection

## 0. 论文基础信息

| 项目 | 内容 |
| --- | --- |
| 中文标题 | 面向恶意流量检测的频域混合数据增强 |
| 作者 | Yuhao Yan、Bo Lang、Xiangyu Li |
| 发表 | CCS 2026 · ACM 正式版，CC BY 4.0 |
| 研究方向 | 跨分布恶意流量二分类 |
| 方法 | 频域混合与跨类线性增强 |
| 数据 | CIRA-CIC-DoHBrw2020、CIC-IDS2017、CSE-CIC-IDS2018、MAWILab、CSD 私有流量 |
| 产物 | 见 §7 |
| PDF | [[00-inbox/PDFs/2026-CCS-Frequency-Domain_Mixing_Data_Augmentation_for_Malicious_Traffic_Detection.pdf\|PDF 原文]] |
| 解析稿 | 本地 MinerU 解析（全文） |

## 1. 一句话总结

> 在频域混合论文 D2 的 LSTM 试验中，相较 NoAug，增强提高 F1（0.3865 至 0.9182）并提高实测 FPR（0.0006 至 0.0045）。

## 2. 摘要翻译

### 2.1 摘要原文出处

[[00-inbox/PDFs/2026-CCS-Frequency-Domain_Mixing_Data_Augmentation_for_Malicious_Traffic_Detection.pdf|PDF 原文]]，PDF 第 1 页。 [出版题录](https://doi.org/10.1145/3830454.3846642)

### 2.2 中文摘要译述

论文分析频域混合何时有机会保留类别信息，并在流量序列上加入预增强、跨类线性混合与窗处理。结合原有检测器训练，评估检测 F1 与 FPR 随 OOD 与 ID 条件的变化。结果表中可同时看到召回改善与误报上升的情况。

## 3. 方法动机

采集环境与工具组合有限时，训练流的统计结构覆盖面不足，普通抖动或置换也可能改变原有业务形态。论文在 §3–4 将问题写成怎样选择可扰动的频域成分，同时控制标签相关结构的变化。

### 3.4 问题发现路径

§3 从训练样本对跨环境变化的覆盖不足出发，§4 将增强问题转化为频带变化是否保留标签信息，§5 再用人工环境留出和真实日期划分检查该假设。

### 3.5 科学假设形成

修改频带组成和时域边缘过渡可增加训练变化，仍能保留足够的类相关信息。这里的总体 F1 和固定低 FPR 下的召回是独立假设。

D2 的 LSTM 在 Table 2 同时出现 F1 上升与 FPR 上升。Fig. 5 在 D1 的很低误报区间给出部分骨干的召回反例，Fig. 6 用消融分离线性混合与窗处理的影响。

## 4. 方法设计

| 输入 | 处理 | 输出 | 目的 |
| --- | --- | --- | --- |
| 训练流序列 | 固定底层检测器输入并做预增强 | 候选序列 | 扩展训练形态 |
| 频域分量与训练标签 | 按方法组合频域和线性混合并施加窗 | 增强训练样本 | 改变波形细节同时维持主要判别信息 |
| 原始训练流和增强流 | 训练原有检测器并保留未增强对照 | OOD/ID 检测输出 | 对照同一骨干的变化 |

### 机制与适用条件

理论论证依赖低频成分主要承载类别信息、高频扰动相对少改变条件标签的假设。真实数据须用各底层模型的误报和召回验证该假设。Fig. 6 对预增强、线性混合和窗处理分模块做消融。删去线性混合的 F1 下滑与删窗导致 FPR 上升，是两类不同的归因。

![[10-outputs/key-figures/images/2026-CCS-Frequency-Domain_Mixing_Data_Augmentation_for_Malicious_Traffic_Detecti__Figure_6__bc76b42f2b794594.jpg]]

图源为论文 Figure 6。

### 4.5 进一步复核

§4 的论证以低频分量承载更多标签信息为前提。若换环境时主要变化发生在低频，或同一类的有效判别信号位于高频，增强可能改变条件标签分布。因而先固定骨干和母流分组，再分别查低 FPR 区间与同分布代价，更能解释收益来自训练多样性还是工作点移动。

## 5. 与其他方法对比

在 LSTM、Transformer、DF、SmartDetector、MATEC、Whisper、LUCID 等配置上比较 NoAug、Jittering、Permutation、RM、Mixup、FreqMix、Rosetta。Rosetta 适用输入有限。分别使用同模型的性能变化与不同模型的端到端比较。

## 6. 实验表现与优势

| 实验口径 | 说明 |
| --- | --- |
| 观测点 | 公开测试床、骨干链路和私有真实环境的流，增强在离线训练特征上进行。 |
| 评价单位 | 恶意或正常标签的流和包特征序列 |
| 可用输入 | 包长序列。部分底层检测器额外使用方向和包间隔，依模型配置。 |
| 划分与访问条件 | 人工数据以浏览器、DoH 服务组合和攻击环境/来源构成 D1–D4；真实数据 D5–D6 按采集日期划分。训练侧再分验证以检查 ID，留出环境/日期衡量 OOD。 |
| 指标 | 二分类 F1、FPR 和 ROC 的指定工作区间 |

### 关键结果

| 条件 | 指标 | 作者报告 | 对照与说明 | 原文位置 |
| --- | --- | --- | --- | --- |
| D2 人工 OOD，LSTM | F1 与 FPR | 0.9182 / 0.0045 | NoAug 0.3865 / 0.0006，Mixup 0.9039 / 0.0027 | PDF 第 10 页，§5.2，Table 2 |
| D5 MAWILab，Whisper | F1 与 FPR | 0.4850 / 0.1682 | NoAug 0.4315 / 0.2024，Mixup 0.4644 / 0.1679 | PDF 第 11 页，§5.3，Table 3 |
| D1 的低误报区间 | 固定 FPR 的 TPR | LSTM、Transformer、DF 有低端 TPR 退化 | 不增强训练在部分低 FPR 区间更高 | PDF 第 10–12 页，Fig. 5 |

### 局限性

二分类平均指标会掩盖低误报区域的负迁移。D1–D3 同时改变浏览器、解析服务或恶意流量来源，不能由单次对照分离这些因素。MAWILab 的标签噪声和 CSD 私有采集限制跨站复核。§5.4 还报告同分布收益和代价。MinerU 个别数学符号有替换字符，表值取 PDF。

## 7. 学习与应用

### 7.1 产物状态

论文给出的增强实现地址，查询时返回 404。 [论文所载地址](https://github.com/Yebmoon/Freqmix_imp)

### 7.2 复核与迁移

先按环境、时间和原流标识分组，再生成训练增强，避免同一母流变体跨折。以原输入基线、时域增强和频域增强共用训练预算，在独立校准阈值下比较 ID/OOD F1、TPR、FPR 与负类数。该实验可区分新增样本多样性和宽松阈值带来的收益。

## 8. 总结

频域增强效果应绑定到底层检测器和业务分布，误报预算决定一项 F1 改进是否能转化为可用检出。

## 9. Obsidian 知识链接

- [[04-concepts/malicious-traffic-detection]]
- [[04-concepts/traffic-representation-learning]]
- [[06-tasks/malicious-traffic-detection]]
- [[07-surveys/survey-malicious-traffic-detection]]
- [[08-comparisons/method-comparison-table]]
- [[08-comparisons/dataset-comparison-table]]
- [[12-research-fronts/representation-vs-shallow]]

### 9.6 跨论文关联

[[03-paper-notes/2026-TON-Learning_Invariant_Website_Fingerprints_Across_Heterogeneous_Encrypted_Proxy_Environments|X-EPRINT]]、[[03-paper-notes/2026-CCS-RT-MD__Host-Centric_Real-Time_Detection_of_Multi-Domain_DNS_Data_Exfiltration|RT-MD]]、[[03-paper-notes/2025-TIFS-FG-SAT_Efficient_Flow_Graph_for_Encrypted_Traffic_Classification_Under_Environment_Shifts|FG-SAT]]。具体比较见 [[09-claims/contradictions#2026-12-08　跨论文融合复核|实验条件与交叉证据]]。

## 10. 证据记录

| 作者报告 | 实验条件 | 原文位置 | 证据 ID |
| --- | --- | --- | --- |
| 0.9182 / 0.0045 | D2 人工 OOD，LSTM | PDF 第 10 页，§5.2，Table 2 | EV-20261207-0703 |

[[09-claims/proposition-index]] 的 `CLM-0703` 已于 2026-12-28 按原文条件签审。[[signoff-20261228|核验依据]]。

## 11. 原始资料链接

- [[00-inbox/PDFs/2026-CCS-Frequency-Domain_Mixing_Data_Augmentation_for_Malicious_Traffic_Detection.pdf|PDF 原文]]
- 本地 MinerU 解析（全文）
- [DOI 题录](https://doi.org/10.1145/3830454.3846642)

解析范围为全文。局部符号存在抽取替换，数值按原 PDF 复核。

## 12. 后续问题

若浏览器与 DNS 服务分别留出，并冻结低 FPR 的校准阈值，文中的 F1 增益是否仍反映为 TPR 改善？

## 13. 写作叙事与故事线分析

先分析原有增强的分布假设，再用可控组合切分和真实日期切分补上证据，最后把 F1 改善放回低 FPR 与 ID 代价中解释。
