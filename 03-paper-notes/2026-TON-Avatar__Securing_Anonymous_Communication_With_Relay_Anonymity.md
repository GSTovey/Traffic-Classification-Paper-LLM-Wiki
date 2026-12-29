---
type: paper
title_original: "Avatar: Securing Anonymous Communication With Relay Anonymity"
title_cn: "Avatar：借助中继匿名性保护匿名通信"
authors: ["Hao Zhu", "Mei Wang", "Zengpeng Li", "Jing Chen"]
year: 2026
venue: "TON"
doi: "10.1109/TON.2026.3672539"
url: "https://doi.org/10.1109/TON.2026.3672539"
pdf: "00-inbox/PDFs/2026-TON-Avatar__Securing_Anonymous_Communication_With_Relay_Anonymity.pdf"
mineru_md: "02-parsed-markdown/2026-TON-Avatar__Securing_Anonymous_Communication_With_Relay_Anonymity.md"
status: processed
reading_level: L1
research_area: ["covert communication"]
task: ["network security"]
method: ["unknown"]
dataset: ["论文未明确说明"]
code: unknown
legacy_code_reference: "https://github.com/Jemtaly/pymcl"
relevance: medium
created: "2026-10-26"
updated: "2026-11-20"
paper_id: TP-00326
---

# Avatar: Securing Anonymous Communication With Relay Anonymity

## 0. 论文基础信息
| 项目 | 内容 |
|---|---|
| 原文标题 | Avatar: Securing Anonymous Communication With Relay Anonymity |
| 中文标题 | unknown |
| 作者 | unknown |
| 年份 | 2026 |
| 会议/期刊 | TON |
| 研究方向 | covert communication |
| 任务类型 | network security |
| 方法关键词 | 论文未明确说明 |
| 数据集 | 论文未明确说明 |
| 是否开源 | unknown |
| PDF | [[00-inbox/PDFs/2026-TON-Avatar__Securing_Anonymous_Communication_With_Relay_Anonymity.pdf]] |
| MinerU Markdown | [[02-parsed-markdown/2026-TON-Avatar__Securing_Anonymous_Communication_With_Relay_Anonymity]] |

## 1. 一句话总结

> Avatar 将作者实现和原 Tor 协议的时间测量用于评估时间效率的条件性结果。

## 2. 摘要翻译
### 2.1 摘要原文
Onion routing and mix networks are designed to provide users with anonymous Internet access and to prevent the disclosure of real IP addresses. In practice, anonymous networks serve various legitimate purposes, such as whistleblowing, circumventing censorship, and safeguarding personal online privacy and security. These systems typically achieve anonymity by introducing a series of relays between the sender and the receiver. An anonymous path, or circuit, is usually composed of multiple relays (commonly three), and onion routing systems such as Tor rely on these circuits to relay trafic and ensure anonymity. Although Tor employs hidden relays (known as bridges) to resist censorship and blocking, most relays are publicly listed, and their identities are visible to circuit initiators during circuit construction, making them susceptible to surveillance and targeted attacks. A malicious relay deviating from the protocol (e.g., injecting modified onions) poses serious threats to system security. An interesting question is how to preserve relay identity privacy while maintaining network functionality. In this paper, we introduce an innovative method for protecting relay privacy within circuits. This is achieved through the application of anonymous credentials, anonymous verifiable random functions (AVRFs), and signatures with key blinding. Additionally, if more than half of the directory authority servers within the current Tor network are compromised, the entire network could collapse. To mitigate this risk, our design distributes trust among more entities, enhancing the network’s resilience against potential adversaries. We have named this approach Avatar to enable users to navigate the online realm with the same freedom, privacy, and anonymity as an Avatar, allowing them to maintain full control over their digital identity. Furthermore, we provide a comprehensive analysis and evaluation of the Avatar framework. The findings indicate that, in comparison to the original Tor network’s onion routing protocol, our proposed protocol exhibits superior time eficiency in many network environments.
### 2.2 中文译述

匿名通信的信任假设与时延开销需要分别评估。作者在不同网络环境下比较协议处理耗时。摘要报告若干网络环境下具有时间优势，未将这句话折算为全局固定加速比。

## 3. 方法动机

### 3.4 问题发现路径

匿名通信的信任假设与时延开销需要分别评估。由此要区分的实验条件见 [[vantage-pairing]]。

### 3.5 可检验问题

跨网络环境的时延差有多少来自路径变化？

## 4. 方法设计

| 输入 | 处理 | 输出 |
| --- | --- | --- |
| 作者实现和原 Tor 协议的时间测量 | 在不同网络环境下比较协议处理耗时 | 时间效率的条件性结果 |

## 5. 与其他方法对比

区分端到端时延、计算时间和观察者能看到的元数据。

## 6. 实验表现与优势

### 6.1 实验范围

原 Tor 洋葱路由为对照。

### 6.5 关键结果

摘要报告若干网络环境下具有时间优势，未将这句话折算为全局固定加速比。 [[00-inbox/PDFs/2026-TON-Avatar__Securing_Anonymous_Communication_With_Relay_Anonymity.pdf#page=1|p. 1]]。

### 6.7 局限性

性能实验不能验证每类观察者下的匿名性。

## 7. 学习与应用

产物线索为 unknown。旧链接保留在元数据中，不计作官方实现。本轮未运行论文代码。相关对照见 [[vantage-pairing]]。

## 8. 总结

性能实验不能验证每类观察者下的匿名性。区分端到端时延、计算时间和观察者能看到的元数据。

## 9. Obsidian 知识链接
- [[encrypted-traffic-analysis]]
- [[04-concepts/traffic-classification]]
- [[method-comparison-table]]

## 10. 证据记录

| 研究对象 | 来源 | 范围 |
| --- | --- | --- |
| Avatar | [[00-inbox/PDFs/2026-TON-Avatar__Securing_Anonymous_Communication_With_Relay_Anonymity.pdf#page=1\|p. 1]] | 原 Tor 洋葱路由为对照。 |

## 11. 原始资料链接

[[00-inbox/PDFs/2026-TON-Avatar__Securing_Anonymous_Communication_With_Relay_Anonymity.pdf|PDF 原文]] · [[02-parsed-markdown/2026-TON-Avatar__Securing_Anonymous_Communication_With_Relay_Anonymity|解析稿]]

## 12. 后续问题

跨网络环境的时延差有多少来自路径变化？ [[00-dashboard/targeted-review-20261228|专题对读]]

## 13. 抽取质量与证据核验
- MinerU 文本可能存在连字符断行、特殊符号替换、公式或表格结构丢失等问题；涉及方法细节、数值和专有名词的内容需回看 PDF。
- DOI、原文链接和代码字段已依据批次元数据及解析文本补入；未发现明确代码仓库时保留 `unknown`。
- 2026-12-28 核对本地原文。摘要层自报结果与表内工作点须分开引用。
