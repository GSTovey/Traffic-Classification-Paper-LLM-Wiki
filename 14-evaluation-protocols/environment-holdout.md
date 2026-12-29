---
type: evaluation-protocol
entity_id: evaluation-protocol/environment-holdout
created: 2026-12-28
status: pending_review
---
# 环境混杂与留出

[[00-dashboard/research-workbench|研究工作台]] · 研究草案，论文结果依原文版本，建议的检验尚未实施。

## 论文如何比较

[[03-paper-notes/2025-TIFS-FG-SAT_Efficient_Flow_Graph_for_Encrypted_Traffic_Classification_Under_Environment_Shifts|FG-SAT]] [[00-inbox/PDFs/2025-TIFS-FG-SAT_Efficient_Flow_Graph_for_Encrypted_Traffic_Classification_Under_Environment_Shifts.pdf#page=8|p. 8]] 随机与变化因素留出下应用准确率为 95.16% 和 89.79%。[[03-paper-notes/2025-CCS-Training_Robust_Classifiers_for_Classifying_Encrypted_Traffic_under_Dynamic_Network_Conditions|MetaTraffic]] [[00-inbox/PDFs/2025-CCS-Training_Robust_Classifiers_for_Classifying_Encrypted_Traffic_under_Dynamic_Network_Conditions.pdf#page=8|p. 8]] 同批原始业务跨路径重放，[[03-paper-notes/2026-TON-Learning_Invariant_Website_Fingerprints_Across_Heterogeneous_Encrypted_Proxy_Environments|X-EPRINT]] p. 13（本地存档） 留出浏览器代理组合。三种设计的外推范围不同。

## 可执行的对照

画出类别 × 环境表，逐格列设备、活动、流和日期。固定任务分别留出设备、路径、组合；完整方案与环境字段基线共用样本。

## 报告与判退条件

报告最差组及类覆盖。若某类只在一个环境出现，环境解释无法排除。重放只隔离路径变化，泛化到新活动需另留父样本。

[[ce450]] · [[cira-doh]] · [[environment-crossing]]
