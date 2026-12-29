---
type: paper
title_original: "TridentDNS: Detecting Diverse DNS Tunnels Via Multidimensional Features"
title_cn: "TridentDNS：基于多维特征的多类 DNS 隧道检测"
authors: ["Lin Ye", "Runze Xie", "Zhongyun Hua", "Yunting Zhang", "Wei Jiang"]
year: 2026
venue: "TDSC"
doi: "10.1109/TDSC.2026.3741607"
url: "https://doi.org/10.1109/TDSC.2026.3741607"
pdf: "00-inbox/PDFs/2026-TDSC-TridentDNS__Detecting_Diverse_DNS_Tunnels_Via_Multidimensional_Features.pdf"
mineru_md: "02-parsed-markdown/2026-TDSC-TridentDNS__Detecting_Diverse_DNS_Tunnels_Via_Multidimensional_Features.md"
status: processed
reading_level: L2
research_area: ["dns security"]
task: ["network security"]
method: ["unknown"]
dataset: ["QUIC"]
code: "unknown"
relevance: medium
created: "2026-10-26"
updated: "2026-12-28"
citation_status: "early_access"
citation_key: "ye2026tridentdns"
publication_checked: "2026-12-28"
publication_title: "TridentDNS: Detecting Diverse DNS Tunnels via Multidimensional Features"
publication_container: "IEEE Transactions on Dependable and Secure Computing"
pages: "1-18"
paper_id: TP-00319
---

# TridentDNS: Detecting Diverse DNS Tunnels Via Multidimensional Features

## 0. 论文基础信息
| 项目 | 内容 |
|---|---|
| 原文标题 | TridentDNS: Detecting Diverse DNS Tunnels Via Multidimensional Features |
| 中文标题 | unknown |
| 作者 | unknown |
| 年份 | 2026 |
| 会议/期刊 | TDSC |
| 研究方向 | dns security |
| 任务类型 | network security |
| 方法关键词 | 论文未明确说明 |
| 数据集 | QUIC |
| 是否开源 | unknown |
| PDF | [[00-inbox/PDFs/2026-TDSC-TridentDNS__Detecting_Diverse_DNS_Tunnels_Via_Multidimensional_Features.pdf]] |
| MinerU Markdown | [[02-parsed-markdown/2026-TDSC-TridentDNS__Detecting_Diverse_DNS_Tunnels_Via_Multidimensional_Features]] |

## 1. 一句话总结

> TridentDNS 将正常 DNS 的会话、域名与流观测用于评估异常判定。

## 2. 摘要翻译
### 2.1 摘要原文
Domain Name System (DNS) tunneling encapsulates data in DNS messages to establish covert communication channels. It is widely employed by adversaries for data exfiltration and network intrusion. Existing detection studies primarily focus on conventional DNS tunnels that employ centralized architectures and domain-relay communication for high-throughput data exfiltration. However, heterogeneous DNS tunnels that depart from this design, such as those employing IP-direct communication or distributed architectures, remain largely underexplored, as their stealthier and more diverse behaviors make them harder to systematically model and detect. To address these challenges, we propose TridentDNS, a heterogeneous DNS tunnel detection framework based on multidimensional features. TridentDNS adopts an unsupervised anomaly detection paradigm to learn normal DNS patterns from benign traffic and detect anomalous traffic. To ensure anomaly-free training data, TridentDNS employs a multistage-filtering-based online learning framework that filters anomalous samples during training. Recognizing that heterogeneous DNS tunnels may employ distributed architectures or IP-direct communication, TridentDNS jointly analyzes DNS sessions, domain names, and traffic flows via a multidimensional fusion strategy. It further introduces novel features at both the domain and flow dimensions. To overcome the shortage of heterogeneous DNS tunneling data, we developed HiveTunnel, a highly customizable DNS tunneling testing tool. Experimental results demonstrate that TridentDNS achieves strong detection performance on conventional high-throughput DNS tunnels and benign DNS traffic, while effectively detecting all evaluated heterogeneous DNS tunnel types.
### 2.2 中文译述

异构 DNS 隧道的会话与流统计分布不同，单视图异常分数可能遗漏局部偏差。作者多级筛选后更新正常模型，融合三个粒度的异常证据。摘要报告覆盖全部受测异构隧道类型。类型覆盖不等于逐流召回为 100%。

## 3. 方法动机

### 3.4 问题发现路径

异构 DNS 隧道的会话与流统计分布不同，单视图异常分数可能遗漏局部偏差。由此要区分的实验条件见 [[open-world-budget]]。

### 3.5 可检验问题

同一主机产生多个解析会话后，按主机计算的误报还稳定吗？

## 4. 方法设计

| 输入 | 处理 | 输出 |
| --- | --- | --- |
| 正常 DNS 的会话、域名与流观测 | 多级筛选后更新正常模型，融合三个粒度的异常证据 | 异常判定 |

## 5. 与其他方法对比

与 RT-MD 按同一主体和时间范围重新定义告警才能比较误报。

## 6. 实验表现与优势

### 6.1 实验范围

作者对常规、异构隧道与正常流量分别测试。表 V 是查询类型组成，不能作检测率表。

### 6.5 关键结果

摘要报告覆盖全部受测异构隧道类型。类型覆盖不等于逐流召回为 100%。 [[00-inbox/PDFs/2026-TDSC-TridentDNS__Detecting_Diverse_DNS_Tunnels_Via_Multidimensional_Features.pdf#page=1|p. 1]]。

### 6.7 局限性

区分生成语料和部署背景，核查正常模型更新时可用的信息。

## 7. 学习与应用

产物线索为 unknown。本轮未运行论文代码。相关对照见 [[open-world-budget]]。

## 8. 总结

区分生成语料和部署背景，核查正常模型更新时可用的信息。与 RT-MD 按同一主体和时间范围重新定义告警才能比较误报。

## 9. Obsidian 知识链接
- [[encrypted-traffic-analysis]]
- [[04-concepts/traffic-classification]]
- [[method-comparison-table]]

## 10. 证据记录

| 研究对象 | 来源 | 范围 |
| --- | --- | --- |
| TridentDNS | [[00-inbox/PDFs/2026-TDSC-TridentDNS__Detecting_Diverse_DNS_Tunnels_Via_Multidimensional_Features.pdf#page=1\|p. 1]] | 作者对常规、异构隧道与正常流量分别测试。表 V 是查询类型组成，不能作检测率表。 |

## 11. 原始资料链接

[[00-inbox/PDFs/2026-TDSC-TridentDNS__Detecting_Diverse_DNS_Tunnels_Via_Multidimensional_Features.pdf|PDF 原文]] · [[02-parsed-markdown/2026-TDSC-TridentDNS__Detecting_Diverse_DNS_Tunnels_Via_Multidimensional_Features|解析稿]]

## 12. 后续问题

同一主机产生多个解析会话后，按主机计算的误报还稳定吗？ [[00-dashboard/targeted-review-20261228|专题对读]]

## 13. 抽取质量与证据核验
- MinerU 文本可能存在连字符断行、特殊符号替换、公式或表格结构丢失等问题；涉及方法细节、数值和专有名词的内容需回看 PDF。
- DOI、原文链接和代码字段已依据批次元数据及解析文本补入；未发现明确代码仓库时保留 `unknown`。
- 2026-12-28 核对本地原文。摘要层自报结果与表内工作点须分开引用。

## 2026-12-28　出版题录

[IEEE Transactions on Dependable and Secure Computing](https://doi.org/10.1109/TDSC.2026.3741607)，2026, 1–18, Early Access。

**相邻工作**　[[03-paper-notes/2026-CCS-RT-MD__Host-Centric_Real-Time_Detection_of_Multi-Domain_DNS_Data_Exfiltration|RT-MD：以主机为中心的多域名 DNS 数据外泄实时检测]]。对读重点为主机和域名指标粒度。
