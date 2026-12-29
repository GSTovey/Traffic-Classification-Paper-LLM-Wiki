---
paper_id: TP-00364
type: paper
title_original: 'sPAR: (Somewhat) Practical Anonymous Router'
title_cn: sPAR：具备原型实测的单路由匿名通信系统
authors:
- Debajyoti Das
- Jeongeun Park
- Hyewon Sung
year: 2026
venue: CCS
doi: 10.1145/3830454.3846728
url: https://doi.org/10.1145/3830454.3846728
pdf: 00-inbox/PDFs/2026-CCS-sPAR__(Somewhat)Practical_Anonymous_Router.pdf
mineru_md: ''
status: processed
reading_level: L3
research_area:
- 单不可信路由的匿名批处理通信
task:
- 单不可信路由的匿名批处理通信
method:
- 同态加密与多方初始化
dataset:
- C++/TFHE 原型基准，20–100 客户端
code: https://github.com/HyewonSung/sPAR
relevance: medium
source_access: open-pdf
extraction_scope: full
created: '2026-12-07'
updated: '2026-12-08'
---

# sPAR: (Somewhat) Practical Anonymous Router

## 0. 论文基础信息

| 项目 | 内容 |
| --- | --- |
| 中文标题 | sPAR：具备原型实测的单路由匿名通信系统 |
| 作者 | Debajyoti Das、Jeongeun Park、Hyewon Sung |
| 发表 | CCS 2026 · ACM 正式版，CC BY 4.0 |
| 研究方向 | 单不可信路由的匿名批处理通信 |
| 方法 | 同态加密与多方初始化 |
| 数据 | C++/TFHE 原型基准，20–100 客户端 |
| 产物 | 公开可访问 |
| PDF | [[00-inbox/PDFs/2026-CCS-sPAR__(Somewhat)Practical_Anonymous_Router.pdf\|PDF 原文]] |
| 解析稿 | 本地 MinerU 解析（全文） |

## 1. 一句话总结

> sPAR Table 5 在当前 TFHE 后端对 20/100 客户端测得每轮 251.7/6087.9 秒，13.1/318.9 秒为换用 GPU 自举算子的投影值。

## 2. 摘要翻译

### 2.1 摘要原文出处

[[00-inbox/PDFs/2026-CCS-sPAR__(Somewhat)Practical_Anonymous_Router.pdf|PDF 原文]]，PDF 第 1 页。 [出版题录](https://doi.org/10.1145/3830454.3846728)

### 2.2 中文摘要译述

sPAR 用一次性多方设置与每轮新随机性实现单个不可信路由上的匿名消息批处理。原型测得各阶段和端到端时延，并给出 GPU 自举加速的投影。其落地证据集中在密码协议可实现性及当前算量。

## 3. 方法动机

Shi–Wu 的 NIAR 给出单路由器模型，但旧设置依赖某一置换，重复多轮会暴露同一顺序或需要重新初始化。§2 把重复多轮、无可信基础设施、可实现密码原语三个要求合成同一系统问题。

### 3.4 问题发现路径

§2 从单个不可信路由、每轮随机置换、摊薄设置成本三项要求导出批处理密码协议，§5 将协议复杂度落实到逐阶段计时。

### 3.5 科学假设形成

将一次性设置从每轮置换中解耦允许重用设置，实际成本主要由测试后端中累积的逐轮计算和参与者同步决定。

§5 的 Tables 4–5 分开各阶段 CPU 时间和每轮延迟，GPU 列只是替换自举算子的估算。§6.1 单列客户端可用性限制与讨论。

## 4. 方法设计

| 输入 | 处理 | 输出 | 目的 |
| --- | --- | --- | --- |
| 参与者和密码参数 | 一次性多方初始化 | 公共加密上下文 | 避免每轮重新设置特定置换 |
| 客户端密文及每轮随机性 | 路由器同态放置和不经意排序 | 随机化后的密文批次 | 隐藏输入与输出联系 |
| 匿名批次 | 参与者按协议提交部分解密 | 本轮消息输出 | 将匿名性质落实到所定义的威胁模型 |

### 机制与适用条件

选择同态桶内操作让许多独立工作可并行，逐个客户端放置却受加密状态更新顺序约束。§5 把查询生成、放置、排序和解密的时延分别量出，说明端到端时延不能从一个自举操作的耗时直接外推。§6.1 给出客户端离线时的门限扩展讨论。

![[10-outputs/key-figures/images/2026-CCS-sPAR___Somewhat_Practical_Anonymous_Router__Figure__08030a9d9e68cc3d.jpg]]

图源为论文 Figure 2(a)。

### 4.5 进一步复核

批中的消息数增长时，顺序执行的放置阶段和每个参与者的部分解密共同影响端到端时延。比较其他匿名协议时至少先约定参与者可用性、路由信任和计时起止，否则一条单核或投影数字难以代表用户感知延迟。

## 5. 与其他方法对比

与 Shi–Wu NIAR 的比较集中于每轮置换与设置重用，Tor/mixnet 用作匿名系统背景。性能证据来自本论文原型及单独标记的投影。

## 6. 实验表现与优势

| 实验口径 | 说明 |
| --- | --- |
| 观测点 | 不可信路由侧处理每轮密文，客户端分别观测自身消息与协议定义的输出。 |
| 评价单位 | 一轮匿名消息批次和其中的客户端消息 |
| 可用输入 | 客户端加密消息、该轮随机性与一次性多方初始化生成的上下文。 |
| 划分与访问条件 | 原型对 20、40、60、80、100 客户端分别测执行时间。GPU 项依公开算子性能投影。 |
| 指标 | 客户端规模、每消息模块 CPU 时间、每轮端到端延迟 |

### 关键结果

| 条件 | 指标 | 作者报告 | 对照与说明 | 原文位置 |
| --- | --- | --- | --- | --- |
| C++/TFHE 原型，4 个 OpenMP 线程 | 每轮延迟 | 20 客户端 251.7 秒，100 客户端 6087.9 秒 | 40/60/80 客户端分别 979.6、2167.3、3854.2 秒 | PDF 第 12 页，§5.1，Table 5 |
| 替换 GPU 自举算子后的估计 | 每轮延迟投影 | 20 客户端 13.1 秒，100 客户端 318.9 秒 | 其余成本沿用所测值 | PDF 第 12 页，Table 5 注释 |

### 局限性

原型与 GPU 投影使用不同证据类型，需成对报告两列。匿名性受论文密码和参与模型约束。现有原型不能直接说明在线路由的吞吐、丢包容错或交互体验，客户端离线情形作为扩展讨论。作者仓库 README 说明当前默认参数与论文原版不同，复核应切到文章参数配置。

## 7. 学习与应用

### 7.1 产物状态

C++/TFHE 原型和论文参数复核说明。[作者产物](https://github.com/HyewonSung/sPAR)

### 7.2 复核与迁移

在受控密码原型环境可用文章参数重测每轮并分别统计计算、通信和等待参与者的耗时。比较优化时锁定客户端数和安全参数，对 GPU 估计复测全管道而非合成单核指标。

## 8. 总结

摊薄多方设置成本后，每轮仍有同态放置与客户端同步成本。系统性能取决于端到端路径。

## 9. Obsidian 知识链接

- [[04-concepts/anonymous-traffic-identification]]
- [[04-concepts/censorship-circumvention]]
- [[07-surveys/survey-encrypted-traffic-analysis]]
- [[08-comparisons/method-comparison-table]]
- [[08-comparisons/dataset-comparison-table]]

### 9.6 跨论文关联

[[03-paper-notes/2026-CCS-Evaluating_Practical_Enumeration_and_Blocking_Attacks_on_the_Snowflake_Circumvention_System|Snowflake 韧性测量]]。具体比较见 [[09-claims/contradictions#2026-12-08　跨论文融合复核|实验条件与交叉证据]]。

## 10. 证据记录

| 作者报告 | 实验条件 | 原文位置 | 证据 ID |
| --- | --- | --- | --- |
| 20 客户端 251.7 秒，100 客户端 6087.9 秒 | C++/TFHE 原型，4 个 OpenMP 线程 | PDF 第 12 页，§5.1，Table 5 | EV-20261207-0707 |

[[09-claims/proposition-index]] 的 `CLM-0707` 已于 2026-12-28 按原文条件签审。[[signoff-20261228|核验依据]]。

## 11. 原始资料链接

- [[00-inbox/PDFs/2026-CCS-sPAR__(Somewhat)Practical_Anonymous_Router.pdf|PDF 原文]]
- 本地 MinerU 解析（全文）
- [DOI 题录](https://doi.org/10.1145/3830454.3846728)

解析范围为全文。局部符号存在抽取替换，数值按原 PDF 复核。

## 12. 后续问题

在 100 个客户端、相同安全参数与生产级网络延迟测量中，GPU 后端能提供多大的端到端改善？

## 13. 写作叙事与故事线分析

从理论构造距实用的三个具体缺口切入，再让架构约束对应安全定义与运行模块。性能表将原型和有条件投影同排，保留当前实测瓶颈。
