---
type: feature
entity_id: feature/multi-flow-context
created: 2026-12-28
status: pending_review
---
# 多流上下文与活动真值

[[00-dashboard/research-workbench|研究工作台]] · 研究草案，论文结果依原文版本，建议的检验尚未实施。

## 信号如何产生

[[03-paper-notes/2026-USENIX-Tracegram__Framing_Trace-Level_Traffic_Analysis_with_Temporally-Aware_Multiple_Instance_Learning|Tracegram]] [[00-inbox/PDFs/2026-USENIX-Tracegram__Framing_Trace-Level_Traffic_Analysis_with_Temporally-Aware_Multiple_Instance_Learning.pdf#page=4|p. 4]] 用集合级标签学习多个流的关系。[[03-paper-notes/2026-IWQoS-Odysseus__A_Context-Level_Pre-training_Framework_for_Out-of-Distribution_Encrypted_Traffic_Classification|Odysseus]] [[00-inbox/PDFs/2026-IWQoS-Odysseus__A_Context-Level_Pre-training_Framework_for_Out-of-Distribution_Encrypted_Traffic_Classification.pdf#page=6|p. 6]] 在划分后开窗。[[03-paper-notes/2026-TON-FlowETC__Behavioral_Modeling_and_Adaptive_Decision_for_Encrypted_Traffic_Classification|FlowETC]] [[00-inbox/PDFs/2026-TON-FlowETC__Behavioral_Modeling_and_Adaptive_Decision_for_Encrypted_Traffic_Classification.pdf#page=15|p. 15]] 的复用特征另依赖历史行为。

## 最小对照

比较当前流、仅过去邻流、离线双侧邻流。按父活动和抓包分组，扰乱邻居时间或匹配同设备无关流，单列索引成本。

## 何时失效

活动分类增益无法验证每条流归属。若换同设备邻居仍有效，应检查终端线索。未来邻居有用时需计等待成本。

[[cohort-retention]] · [[prefix-budget]]
