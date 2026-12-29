---
type: dataset
entity_id: dataset/cse-cic-ids2018
created: 2026-12-28
status: pending_review
---
# CSE-CIC-IDS2018 与 NetFlow 派生版

[[00-dashboard/research-workbench|研究工作台]] · 研究草案，论文结果依原文版本，建议的检验尚未实施。

## 来源、单位与版本

[[03-paper-notes/2025-NIPS-Self-Supervised_Learning_of_Graph_Representations_for_Network_Intrusion_Detection|GraphIDS]] [[00-inbox/PDFs/2025-NIPS-Self-Supervised_Learning_of_Graph_Representations_for_Network_Intrusion_Detection.pdf#page=9|p. 9]] 表 3 中 v3 含时间特征，v2 的特征和流汇聚定义不同。记录原始采集、转换器、版本和流级标签如何映射，避免把两版看作独立采集。

## 原文对照与谱系

GraphIDS / Anomal-E 的 PR-AUC 均值在 v3 为 0.8819 / 0.2555，在 v2 为 0.9201 / 0.9287。表内均值次序变化，差异尚不能归给时间特征。

## 复用前检查

固定同一原始事件和标签，再交叉改变流汇聚规则与时间字段。无法回连的样本另报覆盖率。原始攻击事件级隔离情况须查具体派生版。

[[graph-structure]] · [[matched-ablation]]
