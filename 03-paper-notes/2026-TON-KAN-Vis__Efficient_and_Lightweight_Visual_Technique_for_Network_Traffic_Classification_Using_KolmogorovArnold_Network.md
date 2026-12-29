---
type: paper
title_original: "KAN-Vis: Efficient and Lightweight Visual Technique for Network Traffic Classification Using Kolmogorov–Arnold Network"
title_cn: "KAN-Vis：基于 Kolmogorov–Arnold 网络的轻量可视化流量分类"
authors: ["Anurag Dutta", "Pallavi Anand", "Sangita Roy", "Rajat Subhra Chakraborty"]
year: 2026
venue: "TON"
doi: "10.1109/TON.2026.3722338"
url: "https://doi.org/10.1109/TON.2026.3722338"
pdf: "00-inbox/PDFs/2026-TON-KAN-Vis__Efficient_and_Lightweight_Visual_Technique_for_Network_Traffic_Classification_Using_KolmogorovArnold_Network.pdf"
mineru_md: "02-parsed-markdown/2026-TON-KAN-Vis__Efficient_and_Lightweight_Visual_Technique_for_Network_Traffic_Classification_Using_KolmogorovArnold_Network.md"
status: processed
reading_level: L2
research_area: ["encrypted traffic"]
task: ["traffic classification"]
method: ["unknown"]
dataset: ["ISCX, QUIC"]
code: "https://github.com/Anurag-Dutta/KAN-Vis"
relevance: medium
created: "2026-10-26"
updated: "2026-11-20"
paper_id: TP-00330
---

# KAN-Vis: Efficient and Lightweight Visual Technique for Network Traffic Classification Using Kolmogorov–Arnold Network

## 0. 论文基础信息
| 项目 | 内容 |
|---|---|
| 原文标题 | KAN-Vis: Efficient and Lightweight Visual Technique for Network Traffic Classification Using Kolmogorov–Arnold Network |
| 中文标题 | unknown |
| 作者 | unknown |
| 年份 | 2026 |
| 会议/期刊 | TON |
| 研究方向 | encrypted traffic |
| 任务类型 | traffic classification |
| 方法关键词 | 论文未明确说明 |
| 数据集 | ISCX, QUIC |
| 是否开源 | unknown |
| PDF | [[00-inbox/PDFs/2026-TON-KAN-Vis__Efficient_and_Lightweight_Visual_Technique_for_Network_Traffic_Classification_Using_KolmogorovArnold_Network.pdf]] |
| MinerU Markdown | [[02-parsed-markdown/2026-TON-KAN-Vis__Efficient_and_Lightweight_Visual_Technique_for_Network_Traffic_Classification_Using_KolmogorovArnold_Network]] |

## 1. 一句话总结

> KAN-Vis 将随时间变化的包长直方图用于评估流类别与网站类别。

## 2. 摘要翻译
### 2.1 摘要原文
Network trafic classification is a problem of fundamental importance in network security, and has been widely researched. However, the complexity of the problem has increased substantially in recent years, since most modern network trafic is encrypted end-to-end, and often further protected using VPN, and anonymization schemes like Tor. Existing methods have extracted important statistical features from the network trafic flow and used them to classify the trafic using machine learning. In this research, a set of four visual network trafic classifiers (KAN-VIS) based on the novel Kolmogorov-Arnold Network architecture is proposed. The input to these models will be a pictorial representation of the time series of packet-size histograms. The models were evaluated across five benchmark datasets. On ISCX datasets, KAN-VIS outperforms state-of-the-art techniques by 2.03%, 0.52%, and 1.98% for regular, Tor-encrypted, and VPN-protected trafic flows, respectively. KAN-VIS models also generalize for modern encryption protocols, where they achieve a 3.24% improvement over the best of existing ensemble models on CIC-IDS-2018 botnet detection, a 0.13% improvement over the state-of-the-art CNN on CESNET-QUIC22 with the IETF QUIC v1 protocol, and a 1.09% improvement on CipherSpectrum with TLS 1.3 for 40-class website fingerprinting.
### 2.2 中文译述

同一包长序列可以形成不同视觉表示，模型收益可能来自输入重排。作者构成图像后用四种 KAN 视觉分类器评估。作者在 CESNET-QUIC22 上报告相对所测最强 CNN 的 0.13% 改善。TLS 1.3 网站任务的 1.09% 属于另一数据集。

## 3. 方法动机

### 3.4 问题发现路径

同一包长序列可以形成不同视觉表示，模型收益可能来自输入重排。由此要区分的实验条件见 [[packet-size-direction]]。

### 3.5 可检验问题

固定分箱以后，准确率差距还剩多少？

## 4. 方法设计

| 输入 | 处理 | 输出 |
| --- | --- | --- |
| 随时间变化的包长直方图 | 构成图像后用四种 KAN 视觉分类器评估 | 流类别与网站类别 |

## 5. 与其他方法对比

在相同分箱和时间预算下替换分类器，再固定分类器替换直方图。

## 6. 实验表现与优势

### 6.1 实验范围

ISCX 系列、CIC-IDS-2018、CESNET-QUIC22、CipherSpectrum 等。

### 6.5 关键结果

作者在 CESNET-QUIC22 上报告相对所测最强 CNN 的 0.13% 改善。TLS 1.3 网站任务的 1.09% 属于另一数据集。 [[00-inbox/PDFs/2026-TON-KAN-Vis__Efficient_and_Lightweight_Visual_Technique_for_Network_Traffic_Classification_Using_KolmogorovArnold_Network.pdf#page=7|p. 7]]。

### 6.7 局限性

不同任务的改善不能直接平均，微小差距需要重复试验。

## 7. 学习与应用

产物线索为 https://github.com/Anurag-Dutta/KAN-Vis 本轮未运行论文代码。相关对照见 [[packet-size-direction]]。

## 8. 总结

不同任务的改善不能直接平均，微小差距需要重复试验。在相同分箱和时间预算下替换分类器，再固定分类器替换直方图。

## 9. Obsidian 知识链接
- [[encrypted-traffic-analysis]]
- [[04-concepts/traffic-classification]]
- [[method-comparison-table]]

## 10. 证据记录

| 研究对象 | 来源 | 范围 |
| --- | --- | --- |
| KAN-Vis | [[00-inbox/PDFs/2026-TON-KAN-Vis__Efficient_and_Lightweight_Visual_Technique_for_Network_Traffic_Classification_Using_KolmogorovArnold_Network.pdf#page=7\|p. 7]] | ISCX 系列、CIC-IDS-2018、CESNET-QUIC22、CipherSpectrum 等。 |

## 11. 原始资料链接

[[00-inbox/PDFs/2026-TON-KAN-Vis__Efficient_and_Lightweight_Visual_Technique_for_Network_Traffic_Classification_Using_KolmogorovArnold_Network.pdf|PDF 原文]] · [[02-parsed-markdown/2026-TON-KAN-Vis__Efficient_and_Lightweight_Visual_Technique_for_Network_Traffic_Classification_Using_KolmogorovArnold_Network|解析稿]]

## 12. 后续问题

固定分箱以后，准确率差距还剩多少？ [[00-dashboard/targeted-review-20261228|专题对读]]

## 13. 抽取质量与证据核验
- MinerU 文本可能存在连字符断行、特殊符号替换、公式或表格结构丢失等问题；涉及方法细节、数值和专有名词的内容需回看 PDF。
- DOI、原文链接和代码字段已依据批次元数据及解析文本补入；未发现明确代码仓库时保留 `unknown`。
- 2026-12-28 核对本地原文。摘要层自报结果与表内工作点须分开引用。
