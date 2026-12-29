---
paper_id: TP-00361
type: paper
title_original: 'RT-MD: Host-Centric Real-Time Detection of Multi-Domain DNS Data Exfiltration'
title_cn: RT-MD：以主机为中心的多域名 DNS 数据外泄实时检测
authors:
- Pengfei Ren
- Lutong Chen
- Xuanbo Huang
- Jiankang Sun
- Huanjie Zhang
- Jian Li
- Kaiping Xue
year: 2026
venue: CCS
doi: 10.1145/3830454.3832620
url: https://doi.org/10.1145/3830454.3832620
pdf: ''
mineru_md: ''
status: processed
reading_level: L3
research_area:
- 可见 DNS 查询的主机级数据外泄检测
task:
- 可见 DNS 查询的主机级数据外泄检测
method:
- 主机聚合与概率式计数
dataset:
- Žiža DNS 查询
- GraphTunnel 与校园背景
- 作者多域名评测语料
- 校园部署
code: https://github.com/kxxt/rt-md/tree/main/src
relevance: high
source_access: local-vault
extraction_scope: full
created: '2026-12-07'
updated: '2026-12-08'
---

# RT-MD: Host-Centric Real-Time Detection of Multi-Domain DNS Data Exfiltration

## 0. 论文基础信息

| 项目 | 内容 |
| --- | --- |
| 中文标题 | RT-MD：以主机为中心的多域名 DNS 数据外泄实时检测 |
| 作者 | Pengfei Ren、Lutong Chen、Xuanbo Huang、Jiankang Sun、Huanjie Zhang、Jian Li、Kaiping Xue |
| 发表 | CCS 2026 · ACM 正式版，CC BY 4.0 |
| 研究方向 | 可见 DNS 查询的主机级数据外泄检测 |
| 方法 | 主机聚合与概率式计数 |
| 数据 | Žiža DNS 查询、GraphTunnel 与校园背景、作者多域名评测语料、校园部署 |
| 产物 | 公开可访问 |
| PDF | [出版版本](https://doi.org/10.1145/3830454.3832620) |
| 解析稿 | 本地 MinerU 解析（全文） |

## 1. 一句话总结

> RT-MD 在 GraphTunnel 混合背景、目标 FPR 0.001 的校准条件下，Table 2 报告主机级 TPR 0.9474 与实测 FPR 0.0007。

## 2. 摘要翻译

### 2.1 摘要原文出处

[出版版本](https://doi.org/10.1145/3830454.3832620)，PDF 第 1 页。 [出版题录](https://doi.org/10.1145/3830454.3832620)

### 2.2 中文摘要译述

RT-MD 把跨多个域名的可疑查询归并到同一主机，使用近似计数与信息增量估计降低逐查询处理成本。作者在公开 DNS 语料、混合背景、多域名对照和校园部署中分别评估主机检出、误报及处理资源。

## 3. 方法动机

以域为中心的检测单位很难表达同一主机跨域累积的行为，长窗口又会增加响应时间。§3–4 让检测单位与处置对象对齐，并用有界状态避免每个被访问域都成为独立长期状态。

### 3.4 问题发现路径

DNS 网关能看到查询，却需要判断哪台主机出现累积异常。§3 把长期按域跟踪的状态开销和跨域分摊问题转成主机单位及可计量信息增量。

### 3.5 科学假设形成

在同一主机真值和误报预算下，汇集主机的跨域证据可以补充按域方法的可见性，并在网关可承受的状态与吞吐约束内运行。

Tables 1–2 分开公开、混合、全阳性三类语料及可接受和实测 FPR。Table 3 在同机测吞吐和内存，UniqD 的吞吐比 RT-MD 高，因此只能引用实际检测与资源的折衷。

## 4. 方法设计

| 输入 | 处理 | 输出 | 目的 |
| --- | --- | --- | --- |
| 可见 DNS 查询与来源主机 | 识别正常重复查询和已知背景成分 | 待计量事件 | 减少常见服务噪声 |
| 该主机的查询事件 | 以近似去重和基数统计聚合跨域增量 | 主机级信息估计 | 限制内存开销 |
| 信息估计与历史背景 | 与校准后的告警规则比较并输出复核队列 | 主机告警 | 支持运维核对 |

### 机制与适用条件

主机级去重后的增长量与查询总数不同，概率数据结构将状态开销和估计误差带入告警体系。Table 2 同时列可接受 FPR、实测 FPR 与告警数，不能把目标预算读成实测值。Table 3 单独测资源，UniqD 吞吐更高且更省内存，RT-MD 的主要贡献是跨域检测质量与计算开销的折衷。

![[10-outputs/key-figures/images/2026-CCS-RT-MD__Host-Centric_Real-Time_Detection_of_Multi-Domain_DNS_Data_Exfilt__Figure_2__17d75e3d3ee3a33b.jpg]]

图源为论文 Figure 2。

### 4.5 进一步复核

Table 2 在混合 GraphTunnel 背景目标 FPR 0.001 时，RT-MD 与 UniqD 的 TPR 同为 0.9474，实测 FPR 为 0.0007 和 0.0009。若以 19 个正主机计，该 TPR 对应 18/19。把 NAT 后的地址逐条视为终端会使主机分母失真，误报警应按来源映射和可处置单位核对。

## 5. 与其他方法对比

UniqD 按主机计唯一域名，ibHH 原设计主要按域归因。对照使用论文提供的 ibHH 主机口径和三档可接受 FPR，以同表实测值与真值数比较。

## 6. 实验表现与优势

| 实验口径 | 说明 |
| --- | --- |
| 观测点 | DNS 网关日志或能读到查询名的递归处理位置，根据客户端来源聚合。 |
| 评价单位 | 查询逐条处理，检测与 FPR 的真值单位为主机 |
| 可用输入 | DNS 查询名、查询时间和用于归并客户端的主机标识。 |
| 划分与访问条件 | 历史背景供初始化和调门限，另留评估。GraphTunnel 经过来源映射并混入校园背景。部署设独立预热、调门限和三天评估区段。 |
| 指标 | 主机 TPR/FPR、告警计数、查询每秒、CPU 和峰值内存 |

### 关键结果

| 条件 | 指标 | 作者报告 | 对照与说明 | 原文位置 |
| --- | --- | --- | --- | --- |
| GraphTunnel 混合背景，目标 FPR 0.1% | 实测 TPR/FPR | 0.9474 / 0.0007 | UniqD 0.9474 / 0.0009，ibHH 0.8947 / 0.0008 | PDF 第 10 页，§5.3，Table 2 |
| 处理资源对照 | 查询每秒 | RT-MD 1,426,698，峰值内存 1680.55 MiB | UniqD 1,642,800，ibHH 355,474 | PDF 第 10 页，§5.3.1，Table 3 |
| 校园独立部署评估 | 受控验证情景 | 四个情景均有告警 | 告警经人工梳理，网络整体恶意真值未知 | PDF 第 11–12 页，§5.5，Fig. 6 |

### 局限性

NAT 共享 IP、反向 DNS、邮件服务等会改变主机聚合与误报。D_Z 仅 2 个已知正主机，混合 D_G 有 19 个，D_M 只有正主机。D_M 的零 FPR 缺负类分母。DoH 外部链路如不可见明文查询名，不能直接采用该观测条件。抽取中的统计符号以 PDF 表头为准。

## 7. 学习与应用

### 7.1 产物状态

Rust 检测器源码，GPL-3.0。[作者产物](https://github.com/kxxt/rt-md/tree/main/src)

### 7.2 复核与迁移

在组织授权的只读日志评估中，用同一主机标签、校准折和负类背景对照近似主机计数、精确计数和按域汇聚，单列 NAT 后的主机归并不确定性。分别测每查询延迟、内存和手工处置负担，可检验状态复杂度是否兑现为网关收益。

## 8. 总结

选择主机作为检测和处置单位后，需要用解析点可见性、主机映射误差和状态成本解释效果。

## 9. Obsidian 知识链接

- [[04-concepts/malicious-traffic-detection]]
- [[04-concepts/tunnel-detection]]
- [[04-concepts/network-telemetry]]
- [[05-methods/streaming-telemetry-sketch]]
- [[06-tasks/malicious-traffic-detection]]
- [[06-tasks/tunnel-detection]]
- [[07-surveys/survey-malicious-traffic-detection]]
- [[08-comparisons/method-comparison-table]]
- [[08-comparisons/dataset-comparison-table]]

### 9.6 跨论文关联

[[03-paper-notes/2026-CCS-Frequency-Domain_Mixing_Data_Augmentation_for_Malicious_Traffic_Detection|Frequency-Domain Mixing]]、[[03-paper-notes/2026-CCS-Recovering_Process_Variables_from_Industrial_Network_Traffic_via_Search-Based_Optimization|PVParser]]、[[03-paper-notes/2026-TON-FlowETC__Behavioral_Modeling_and_Adaptive_Decision_for_Encrypted_Traffic_Classification|FlowETC]]。具体比较见 [[09-claims/contradictions#2026-12-08　跨论文融合复核|实验条件与交叉证据]]。

## 10. 证据记录

| 作者报告 | 实验条件 | 原文位置 | 证据 ID |
| --- | --- | --- | --- |
| 0.9474 / 0.0007 | GraphTunnel 混合背景，目标 FPR 0.1% | PDF 第 10 页，§5.3，Table 2 | EV-20261207-0704 |

[[09-claims/proposition-index]] 的 `CLM-0704` 已于 2026-12-28 按原文条件签审。[[signoff-20261228|核验依据]]。

## 11. 原始资料链接

- [出版版本](https://doi.org/10.1145/3830454.3832620)
- 本地 MinerU 解析（全文）
- [DOI 题录](https://doi.org/10.1145/3830454.3832620)

解析范围为全文。局部符号存在抽取替换，数值按原 PDF 复核。

## 12. 后续问题

独立网络的 NAT、邮件和 CDN 背景中，主机级真值归并对误报贡献多大？

## 13. 写作叙事与故事线分析

告警归属问题先决定聚合单位，再用状态预算解释检测器实现。跨域语料对照、吞吐和校园部署分别回应不同设计目标。
