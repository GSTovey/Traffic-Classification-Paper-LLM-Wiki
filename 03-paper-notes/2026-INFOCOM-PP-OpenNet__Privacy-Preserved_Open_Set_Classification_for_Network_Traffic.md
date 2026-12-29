---
type: paper
title_original: "PP-OpenNet: Privacy-Preserved Open Set Classification for Network Traffic"
title_cn: "PP-OpenNet：保持隐私的网络流量开放集分类"
authors: ["Jingze Zhang", "Leijie Wu", "Xi Peng", "Qingqing Yang", "Ruilun Liu", "Hong Xu"]
year: 2026
venue: "INFOCOM"
doi: "10.1109/INFOCOM59046.2026.11571190"
url: "https://doi.org/10.1109/INFOCOM59046.2026.11571190"
pdf: "00-inbox/PDFs/2026-INFOCOM-PP-OpenNet__Privacy-Preserved_Open_Set_Classification_for_Network_Traffic.pdf"
mineru_md: "02-parsed-markdown/2026-INFOCOM-PP-OpenNet__Privacy-Preserved_Open_Set_Classification_for_Network_Traffic.md"
status: processed
reading_level: L3
research_area: ["traffic classification"]
task: [unknown]
method: ["open set"]
dataset: [unknown]
code: "unknown"
relevance: medium
created: "2026-10-26"
updated: "2026-11-20"
paper_id: TP-00305
---

# PP-OpenNet: Privacy-Preserved Open Set Classification for Network Traffic

## 0. 论文基础信息
|项目|内容|
|---|---|
|原文标题|PP-OpenNet: Privacy-Preserved Open Set Classification for Network Traffic|
|作者|Jingze Zhang∗, Leijie Wu†, Xi Peng†, Qingqing Yang†, Ruilun Liu‡, Hong Xu∗|
|年份|2026|
|会议/期刊|INFOCOM|
|研究方向|traffic classification|
|方法关键词|open set|
|数据集|ISCXVPN2016、ISCXTor2016、VNAT 构成约 4.966 万序列。目标应用训练与测试 trace 分开，论文测试中未知占 50%。|
|是否开源|unknown|

## 1. 一句话总结

> PP-OpenNet 关注应用预测与开放集分数。

## 2. 摘要翻译
### 2.1 摘要原文
Network traffic classification is a fundamental and ubiquitous task in a wide range of network applications. It plays a critical role in enhancing the Quality of Service (QoS) for network systems and safeguarding Internet users from potential security threats. However, traditional methods relying on Deep Packet Inspection (DPI) face critical limitations. First, packet header and payload inspection poses severe privacy risks. Second, the rapid proliferation of applications introduces diverse, ”unseen” traffic, complicating classification in open-world scenarios. To address these dual challenges, we propose PP-OpenNet, a lightweight deep-learning architecture for open-set traffic classification that relies solely on packet timestamp and length sequences. PP-OpenNet enhances the performance and computational efficiency by introducing disentangled multi-scale feature extraction and recurrent feature fusion mechanisms. We evaluate it on realworld datasets to demonstrate its superiority over state-of-theart baselines and ablation variants in different open-set metrics. To the best of our knowledge, PP-OpenNet represents a novel solution to the dual challenges of open-set recognition and a privacy-preserving design in network traffic classification.
### 2.2 中文译述

识别已知应用与拒绝未知流量是两个相关目标。只看未知排序，可能掩盖模型分不清已知应用的问题。以 1000 包窗口内的时间戳和长度为输入，解耦多尺度提取，用循环模块融合序列证据，再将表示投影到原型判别空间，得到应用预测与开放集分数。

## 3. 方法动机

同时比较已知分类与未知拒绝。若只优化未知排序，已知类错误仍会造成真实应用误判。

### 3.4 问题发现路径

已知类区分和未知拒绝的偏好可能不同。表 I 中 AppScanner 的 UAUROC 略高，而 OSCR 低 9.95 个百分点，提供了检查这种分离的入口。

### 3.5 科学假设形成

多尺度特征经循环融合后可能提高已知类区分，同时保留未知排序。若只在可额外访问历史包时有提升，历史预算仍是竞争解释。

## 4. 方法设计

| 输入 | 处理 | 输出 |
| --- | --- | --- |
| 包时间戳与长度，最多 1000 包的片段 | 解耦多尺度提取，用循环模块融合序列证据，再将表示投影到原型判别空间 | 应用预测与开放集分数 |

### 4.3 模块与信息边界

第 3–4 页由多个尺度提取互补特征，RFF 将各层作为有序输入融合。PVRP 先学习投影，再随机保留部分维度，改变样本与类原型的距离计算。第 5 页去 RFF 后 ACC 降至 91.79%。这项消融未同时验证每个背景的固定阈值误报。

## 5. 与其他方法对比

表 I 的 ACC / OSCR / UAUROC 为 94.34 / 92.08 / 99.35%，AppScanner 为 89.27 / 82.13 / 99.39%。未知排序的最高值和综合开放集表现来自不同方法。

## 6. 实验表现与优势

### 6.1 评价材料与口径

ISCXVPN2016、ISCXTor2016、VNAT 构成约 4.966 万序列。目标应用训练与测试 trace 分开，论文测试中未知占 50%。 [[00-inbox/PDFs/2026-INFOCOM-PP-OpenNet__Privacy-Preserved_Open_Set_Classification_for_Network_Traffic.pdf#page=5|PDF 第 5 页]]。

### 6.7 局限性

2 秒主窗不足时允许向前取至多 8 秒历史包。表中的 0.083 ms 是单样本推理开销，不能代替收集时延。字段最小化也不构成匿名性证明。

## 7. 学习与应用

### 7.1 产物线索

unknown

### 7.2 复核入口

[[open-world-budget]]。参照 [[03-paper-notes/2026-TON-FlowETC__Behavioral_Modeling_and_Adaptive_Decision_for_Encrypted_Traffic_Classification|FlowETC]] [[00-inbox/PDFs/2026-TON-FlowETC__Behavioral_Modeling_and_Adaptive_Decision_for_Encrypted_Traffic_Classification.pdf#page=16|p. 16]] 的条件对读。

## 8. 总结

识别已知应用与拒绝未知流量是两个相关目标。解耦多尺度提取，用循环模块融合序列证据，再将表示投影到原型判别空间。

## 9. Obsidian 知识链接
- [[04-concepts/traffic-classification]]
- [[method-comparison-table]]

## 10. 证据记录
|观点|依据|位置|
|---|---|---|
|PP-OpenNet 的评价范围|ISCXVPN2016、ISCXTor2016、VNAT 构成约 4.966 万序列。目标应用训练与测试 trace 分开，论文测试中未知占 50%。|[[00-inbox/PDFs/2026-INFOCOM-PP-OpenNet__Privacy-Preserved_Open_Set_Classification_for_Network_Traffic.pdf#page=5\|PDF 第 5 页]]|

## 11. 原始资料链接
- PDF：[[00-inbox/PDFs/2026-INFOCOM-PP-OpenNet__Privacy-Preserved_Open_Set_Classification_for_Network_Traffic.pdf|PDF 原文]]
- MinerU：[[02-parsed-markdown/2026-INFOCOM-PP-OpenNet__Privacy-Preserved_Open_Set_Classification_for_Network_Traffic]]

## 12. 后续问题
- 2 秒主窗不足时允许向前取至多 8 秒历史包。复查范围见 [[00-dashboard/targeted-review-20261228]]。

## 13. 写作叙事与故事线分析

先把可见字段限定为时间与长度，再将识别已知类和拒绝未知类放进统一评估，最后用模块消融解释组合表现。与 FlowETC 校园实验对比时，已知比例的混合集和未标注流上界必须分开。

### 原文核对说明
- MinerU 文本可能存在连字符断行、特殊符号替换、公式或表格结构丢失等问题；涉及方法细节、数值和专有名词的内容需回看 PDF。
- DOI、原文链接和代码字段已依据批次元数据及解析文本补入；未发现明确代码仓库时保留 `unknown`。
- 2026-12-28 根据本地 PDF 更新中文译述和实验范围。摘要汇总值与正文具体实验分列，未核实的材料不补值。

**相邻工作**　[[03-paper-notes/2026-TON-When_Pre-Training_Meets_Contrast_Learning__Few-Shot_Encrypted_Traffic_Classification_With_Novelty_Detection|预训练结合对比学习：少样本加密流量分类与新颖性检测]]。对读重点为类别比例与绝对标签数。
