---
type: feature
entity_id: feature/flow-statistics
created: 2026-12-28
status: pending_review
---
# 流统计与有效观测期

[[00-dashboard/research-workbench|研究工作台]] · 研究草案，论文结果依原文版本，建议的检验尚未实施。

## 信号如何产生

包数、字节总量、均值与分位数受观测截止条件影响。[[03-paper-notes/2026-TON-FlowETC__Behavioral_Modeling_and_Adaptive_Decision_for_Encrypted_Traffic_Classification|FlowETC]] [[00-inbox/PDFs/2026-TON-FlowETC__Behavioral_Modeling_and_Adaptive_Decision_for_Encrypted_Traffic_Classification.pdf#page=15|p. 15]] 表 VII 分开移除 PSD、FR。[[03-paper-notes/2026-TDSC-Is_the_Data_Really_Noisy_Rethinking_Traffic_Filtering_for_Encrypted_Traffic_Classification|TraCare]] [[00-inbox/PDFs/2026-TDSC-Is_the_Data_Really_Noisy_Rethinking_Traffic_Filtering_for_Encrypted_Traffic_Classification.pdf#page=4|p. 4]] 则改变过滤规则。

## 最小对照

对齐起点和可见长度，比较计数基线、归一化直方图与保序输入。固定缺失编码，单独报告零流量与短流。

## 何时失效

若优势只出现在完整流或特定过滤规则下，无法外推早期识别。归一化同时丢失总量，须保留仅总量对照。

[[cohort-retention]] · [[appsniffer]]
