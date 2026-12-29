---
type: dataset
entity_id: dataset/appsniffer
created: 2026-12-28
status: pending_review
---
# Appsniffer 与 FlowETC 校园评估

[[00-dashboard/research-workbench|研究工作台]] · 研究草案，论文结果依原文版本，建议的检验尚未实施。

## 来源、单位与版本

[[03-paper-notes/2026-TON-FlowETC__Behavioral_Modeling_and_Adaptive_Decision_for_Encrypted_Traffic_Classification|FlowETC]] [[00-inbox/PDFs/2026-TON-FlowETC__Behavioral_Modeling_and_Adaptive_Decision_for_Encrypted_Traffic_Classification.pdf#page=12|p. 12]] 表 V 用 VPN 转发前的原始侧流量。已知与未知应用的划分不能由随机流留出替代。表 VII 在同任务去掉 PSD 与 FR。

## 原文对照与谱系

[[03-paper-notes/2026-TON-FlowETC__Behavioral_Modeling_and_Adaptive_Decision_for_Encrypted_Traffic_Classification|FlowETC]] [[00-inbox/PDFs/2026-TON-FlowETC__Behavioral_Modeling_and_Adaptive_Decision_for_Encrypted_Traffic_Classification.pdf#page=16|p. 16]] 表 VIII 的校园 UB-FPR 以未标注流为负类，可能混入已知类。三个参数下分别为 4.6%、0.9%、0.6%。锚点召回另有样本来源。

## 复用前检查

将原始侧、隧道外层、校园锚点和未标注背景分组。保留应用划分、历史可用范围和参数选取依据，不将两种分母拼成 ROC。

[[open-world-budget]] · [[multi-flow-context]]
