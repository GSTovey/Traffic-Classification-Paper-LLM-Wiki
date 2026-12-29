---
paper_id: TP-00362
type: paper
title_original: Recovering Process Variables from Industrial Network Traffic via Search-Based Optimization
title_cn: 基于搜索优化的工业网络流量过程变量恢复评估
authors:
- Chuan Sheng
- Shan Jiang
- Jianming Zhao
- Yu Yao
year: 2026
venue: CCS
doi: 10.1145/3830454.3846584
url: https://doi.org/10.1145/3830454.3846584
pdf: ''
mineru_md: ''
status: processed
reading_level: L3
research_area:
- 工控明文流量的过程变量暴露测量
task:
- 工控明文流量的过程变量暴露测量
method:
- 周期性分析与历史记录约束推断
dataset:
- SWaT
- WADI
- SCADA-N
code: unknown
relevance: medium
source_access: local-vault
extraction_scope: title-page
created: '2026-12-07'
updated: '2026-12-08'
---

# Recovering Process Variables from Industrial Network Traffic via Search-Based Optimization

## 0. 论文基础信息

| 项目 | 内容 |
| --- | --- |
| 中文标题 | 基于搜索优化的工业网络流量过程变量恢复评估 |
| 作者 | Chuan Sheng、Shan Jiang、Jianming Zhao、Yu Yao |
| 发表 | CCS 2026 · ACM 正式版，CC BY 4.0 |
| 研究方向 | 工控明文流量的过程变量暴露测量 |
| 方法 | 周期性分析与历史记录约束推断 |
| 数据 | SWaT、WADI、SCADA-N |
| 产物 | 见 §7 |
| PDF | [出版版本](https://doi.org/10.1145/3830454.3846584) |
| 解析稿 | 本地 MinerU 解析（首页题录及摘要，全文证据定位沿用 PDF） |

## 1. 一句话总结

> PVParser Table 4 在明文 SWaT/WADI、35 分钟训练窗及 historian 确认规则下，字段 F1 分别为 0.9859 和 0.9630。

## 2. 摘要翻译

### 2.1 摘要原文出处

[出版版本](https://doi.org/10.1145/3830454.3846584)，PDF 第 1 页。 [出版题录](https://doi.org/10.1145/3830454.3846584)

### 2.2 中文摘要译述

PVParser 用周期结构和时序参考值衡量明文工业流量中可恢复的过程变量。论文分别验证通信周期和字段语义，并把开放数据上的字段结果限定到可观测参考变量。

## 3. 方法动机

协议格式推断可以分出字段，实际告警和工艺诊断更关心字段对应哪个过程变量。§2–4 因此加入独立 historian 记录，并分别对照周期发现与变量恢复，以免把任意周期通信当成过程数据真值。

### 3.4 问题发现路径

§2–4 从周期性工控流量中可能存在过程值出发，把发现周期、确定字段与验证工艺语义拆成三个证据问题。

### 3.5 科学假设形成

在明文工业网络具备同步 historian 时，周期统计可发现待检查路径，独立过程值可支持字段语义核验。周期发现和字段确认的成功率应分别测量。

Table 2 对 SCADA-N 有明示的 10 秒真值，SWaT/WADI 的周期结果以跨段一致性与架构为参照。Table 4 的字段指标另用 historian 和作者的复核规则。

## 4. 方法设计

| 输入 | 处理 | 输出 | 目的 |
| --- | --- | --- | --- |
| 授权工控流量与 historian 记录 | 记录观测路径与时间对齐 | 可对照的参考事件 | 识别观测范围 |
| 周期和参考时序 | 比较明文数据结构与周期统计的可解释性 | 候选变量关联 | 测量潜在暴露 |
| 候选关联与参考语义 | 在受控历史记录上验证 | 字段级精确率、召回和 F1 | 区分周期一致性与语义正确性 |

### 机制与适用条件

历史过程值为字段恢复提供外部参考。只用通信周期无法证明某段负载携带哪一变量。SCADA-N 有预设周期真值而无 historian，SWaT/WADI 有 historian 但缺公开字段对应表。§4 因此使用两种不同类型的核对。

### 4.5 进一步复核

SWaT/WADI 的真值受 historian 能观测到的变量范围和对齐要求约束。跨 6 份 PCAP 的一致性衡量稳定性。后续做安全审计时可分别记录可用负载和可获得参考真值，避免把同一衍生记录的对齐当成独立外部验证。

## 5. 与其他方法对比

NetPlier、BinaryInferno、CAN-D、ByCAN、DP-Reverser、SeMiner 是协议逆向代表方法，以共同的字段确认规则比较其适用阶段。没有覆盖完整流程的同类基线。

## 6. 实验表现与优势

| 实验口径 | 说明 |
| --- | --- |
| 观测点 | 工控监控—控制链路的未加密流量，结合授权 historian 历史记录。 |
| 评价单位 | 设备周期通信路径和与一个历史过程变量对应的字段 |
| 可用输入 | 已采工业流量、过程变量时序记录与参考架构/控制周期信息。 |
| 划分与访问条件 | SCADA-N 有外部轮询周期真值。SWaT/WADI 主要对照 35 分钟训练切片、跨 PCAP 一致性和 historian 数值条件下的人工确认。 |
| 指标 | 周期误差、通信路径一致性、字段精确率/召回率/F1 |

### 关键结果

| 条件 | 指标 | 作者报告 | 对照与说明 | 原文位置 |
| --- | --- | --- | --- | --- |
| SCADA-N 轮询周期核验 | 恢复路径数和周期 | 6/6，平均 10.12 秒 | 设定真值 10 秒 | PDF 第 10 页，§4.1，Table 2 |
| SWaT，35 分钟训练窗 | PV 字段 F1 | 0.9859 | 表内最佳基线 SeMiner 0.7368 | PDF 第 11 页，§4.2，Table 4 |
| WADI，35 分钟训练窗 | PV 字段 F1 | 0.9630 | 表内最佳基线 ByCAN 0.6667 | PDF 第 11 页，§4.2，Table 4 |

### 局限性

SWaT/WADI 真值是基于 historian 的人工验证，文中明示缺公开的 PV–字段对应表。数字依赖所测网络、变量种类和配对条件。方法对加密负载、缺 historian、协议不同或结构不稳定的网络适用性有限（§6）。

## 7. 学习与应用

### 7.1 产物状态

当前证据下未确认可访问的复现产物。

### 7.2 复核与迁移

工控资产的授权防护评估可在合成环境或已有批准的脱敏历史记录上检查协议加密、分区与 historian 可访问性。评估时为路径真值、字段真值和参考数据来源分别记账，可以把读到可观测流程与拿到攻击能力区分开。

## 8. 总结

周期和字段正确性需要全然独立的参考证据。历史工艺记录决定可测试的变量范围。

## 9. Obsidian 知识链接

- [[04-concepts/network-telemetry]]
- [[06-tasks/network-traffic-measurement]]
- [[07-surveys/survey-encrypted-traffic-analysis]]
- [[08-comparisons/method-comparison-table]]
- [[08-comparisons/dataset-comparison-table]]

### 9.6 跨论文关联

[[03-paper-notes/2026-CCS-RT-MD__Host-Centric_Real-Time_Detection_of_Multi-Domain_DNS_Data_Exfiltration|RT-MD]]、[[03-paper-notes/2026-CCS-PhantomChannel__A_Parasitic_Covert_Channel_via_a_Parsing-Boundary_Blind_Spot_in_BLE_Link-Layer_Traffic|PhantomChannel]]、[[03-paper-notes/2026-arXiv-Improving_the_Reliability_of_Anomaly_Detection_for_Encrypted_OPC_UA_Traffic_over_Private_5G|OPC5G]]。具体比较见 [[09-claims/contradictions#2026-12-08　跨论文融合复核|实验条件与交叉证据]]。

## 10. 证据记录

| 作者报告 | 实验条件 | 原文位置 | 证据 ID |
| --- | --- | --- | --- |
| 0.9859 | SWaT，35 分钟训练窗 | PDF 第 11 页，§4.2，Table 4 | EV-20261207-0712 |
| 0.9630 | WADI，35 分钟训练窗 | PDF 第 11 页，§4.2，Table 4 | EV-20261207-0712 |

[[09-claims/proposition-index]] 的 `CLM-0712` 已于 2026-12-28 按原文条件签审。[[signoff-20261228|核验依据]]。

## 11. 原始资料链接

- [出版版本](https://doi.org/10.1145/3830454.3846584)
- 本地 MinerU 解析（首页题录及摘要，全文证据定位沿用 PDF）
- [DOI 题录](https://doi.org/10.1145/3830454.3846584)

解析范围为首页题录及摘要，全文证据定位沿用 PDF。

## 12. 后续问题

独立对齐的受控 historian 和字段级真值能否区分定时一致性、字段恢复与真实工艺语义？

## 13. 写作叙事与故事线分析

从格式和过程语义间的缺口出发，用双来源数据把问题转成可验证的匹配。周期证据、字段证据与消融按层展开。
