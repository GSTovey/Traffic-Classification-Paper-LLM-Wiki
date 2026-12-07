---
type: paper
title_original: 'OceanWhisper: A Covert Communication Scheme for Time-Varying Underwater Acoustic Channels'
title_cn: OceanWhisper：面向时变水声信道的隐蔽通信方案
authors:
- Ming Xu
- Jiajia Wu
- Ling Liu
year: 2026
venue: TIFS
doi: 10.1109/tifs.2026.3750752
url: https://doi.org/10.1109/tifs.2026.3750752
pdf: ''
mineru_md: ''
status: processed
reading_level: L3
research_area:
- 水声信道通信可靠性与可观测性评估
task:
- 水声信道通信可靠性与可观测性评估
method:
- 时延–多普勒估计与信道条件编码
dataset:
- 黄海 Rician 水声测量条件
- 南海 Rayleigh 水声测量条件
- Monte Carlo 信道实现
code: unknown
relevance: low
source_access: local-vault
extraction_scope: full
created: '2026-12-07'
updated: "2026-12-07"
---

# OceanWhisper: A Covert Communication Scheme for Time-Varying Underwater Acoustic Channels

## 0. 论文基础信息

| 项目 | 内容 |
| --- | --- |
| 中文标题 | OceanWhisper：面向时变水声信道的隐蔽通信方案 |
| 作者 | Ming Xu、Jiajia Wu、Ling Liu |
| 发表 | TIFS 2026 · IEEE 正式版，Vol. 21，pp. 9795–9810 |
| 研究方向 | 水声信道通信可靠性与可观测性评估 |
| 方法 | 时延–多普勒估计与信道条件编码 |
| 数据 | 黄海 Rician 水声测量条件、南海 Rayleigh 水声测量条件、Monte Carlo 信道实现 |
| 产物 | 见 §7 |
| PDF | [出版版本](https://doi.org/10.1109/tifs.2026.3750752) |
| 解析稿 | 本地 MinerU 解析（全文） |

## 1. 一句话总结

> OceanWhisper 在 Table III 的 Rayleigh 仿真消融中报告索引认证使替换检测率由 0.503 增为 1.000，替换评价使用 300 次独立试次。

## 2. 摘要翻译

### 2.1 摘要原文出处

[出版版本](https://doi.org/10.1109/tifs.2026.3750752)，PDF 第 1 页。 [出版题录](https://doi.org/10.1109/tifs.2026.3750752)

### 2.2 中文摘要译述

OceanWhisper 面向海况变化与非均匀阵列造成的水声传播失配，联合考虑信道估计误差、通信块可靠性、可观测性及消息完整性。结果来自实测条件驱动的仿真及分模块消融。

## 3. 方法动机

时变水下传播同时带来多径和多普勒扩展，固定编码与网格化估计在复杂场景会产生失配。§II–IV 将问题拆成接收端估计误差、码块可靠性、监听侧判断与消息认证。

## 4. 方法设计

| 输入 | 处理 | 输出 | 目的 |
| --- | --- | --- | --- |
| 多通道水听器观测 | 估计时延–多普勒域信道 | 概率化信道参数 | 减少传播失配 |
| 估计到的信道增益 | 让编码和译码使用随信道变化的可靠性信息 | 信道条件的码块估计 | 维持接收可靠性 |
| 接收块及认证信息 | 核验接收结果并与监听端基线对照 | 可靠性和可观测性指标 | 独立衡量两方性能 |

### 机制与适用条件

NHA-ANM 用连续原子范数描述阵列中的非整数时延和多普勒，PSWF 基用于刻画非均匀阵列效应。增益至 LLR 方差把物理信道参数接到译码可靠性。Table III 另用索引认证消融，展示通信块性能与伪造检测是可分离的贡献。

## 5. 与其他方法对比

信道估计比较 3D-SOMP、B-CPSBL、BLCE；监听侧比较 ED、CBD、GLRT；系统级比较 MLC-PPM、SubExp。三组基线各自回答估计、检测与通信问题。

## 6. 实验表现与优势

| 实验口径 | 说明 |
| --- | --- |
| 观测点 | 非均匀水听器阵列的接收端与文内定义的监听检测器。 |
| 评价单位 | 模拟信道实现下的通信块与检测决策 |
| 可用输入 | 水听器阵列的时变观测、测量衰落条件和信道状态估计。 |
| 划分与访问条件 | 用两个海域实测条件构造 Rician 和 Rayleigh 衰落评估，Monte Carlo 试次独立生成。替换索引验证另用 300 次独立试次。 |
| 指标 | NMSE、BLER、有效速率、监听 ROC/AUC、最小检测误差和替换检测率 |

### 关键结果

| 条件 | 指标 | 作者报告 | 对照与说明 | 原文位置 |
| --- | --- | --- | --- | --- |
| Rayleigh 场景，码块长度 1024 | 索引替换检测率 | 1.000 | 去索引绑定后 0.503，独立替换试次 300 次 | PDF 第 12 页，§V-A，Table III |
| 所测 Rician 和 Rayleigh 场景 | 监听侧 ROC | 所测 GLRT 曲线比两种基线更接近随机判断 | Rician 的 ED/CBD/GLRT 比较见 Table IV | PDF 第 12–13 页，§V-B，Fig. 2、Table IV |

### 局限性

海域数据用于表征传播条件，后续独立仿真不能算作同数量的海试。所测监听检测器的 ROC 只支撑给定信道与检测器范围。观测单位是物理层码块，与网络层 flow 及 TLS/QUIC 流量分类的 FPR 无可比性。

## 7. 学习与应用

### 7.1 产物状态

当前证据下未确认可访问的复现产物。

### 7.2 复核与迁移

可借鉴受控条件下分开验证通信质量、旁路可观测性与消息完整性的消融逻辑。物理层鲁棒性的直接复核需要新的阵列、海况和真实链路测量；本库只索引其与隐蔽通信评价有关的测量证据。

## 8. 总结

在水声试验中需要同时注明信道来源、接收可靠性和监听方能力，才能比较实际可观察性。

## 9. Obsidian 知识链接

- [[04-concepts/tunnel-detection]]
- [[06-tasks/network-traffic-measurement]]
- [[08-comparisons/method-comparison-table]]
- [[08-comparisons/dataset-comparison-table]]

## 10. 证据记录

| 作者报告 | 实验条件 | 原文位置 | 候选 ID |
| --- | --- | --- | --- |
| 1.000 | Rayleigh 场景，码块长度 1024 | PDF 第 12 页，§V-A，Table III | EV-20261207-0708 |

[[09-claims/proposition-index]] 的 `CLM-0708` 待签审。

## 11. 原始资料链接

- [出版版本](https://doi.org/10.1109/tifs.2026.3750752)
- 本地 MinerU 解析（全文）
- [DOI 题录](https://doi.org/10.1109/tifs.2026.3750752)

解析范围为全文。

## 12. 后续问题

独立海试、不同水听器阵列及水下移动路径是否支持同方向的可靠性结论？

## 13. 写作叙事与故事线分析

文章先把阵列与海况失配落到估计模型，继而围绕接收端和监听端的不同目标分别设计指标。端到端结果和模块消融可独立解释。
