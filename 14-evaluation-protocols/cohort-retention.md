---
type: evaluation-protocol
entity_id: evaluation-protocol/cohort-retention
created: 2026-12-28
status: pending_review
---
# 样本过滤、可见性与分母

[[00-dashboard/research-workbench|研究工作台]] · 研究草案，论文结果依原文版本，建议的检验尚未实施。

## 论文如何比较

[[03-paper-notes/2026-TDSC-Is_the_Data_Really_Noisy_Rethinking_Traffic_Filtering_for_Encrypted_Traffic_Classification|TraCare]] [[00-inbox/PDFs/2026-TDSC-Is_the_Data_Really_Noisy_Rethinking_Traffic_Filtering_for_Encrypted_Traffic_Classification.pdf#page=4|p. 4]] 表 I–II 交叉训练过滤和测试过滤。[[03-paper-notes/2026-USENIX-Tracegram__Framing_Trace-Level_Traffic_Analysis_with_Temporally-Aware_Multiple_Instance_Learning|Tracegram]] [[00-inbox/PDFs/2026-USENIX-Tracegram__Framing_Trace-Level_Traffic_Analysis_with_Temporally-Aware_Multiple_Instance_Learning.pdf#page=11|p. 11]] 表 5 的任务真值属于活动集合，流上的临时标签不能独立证明连接归属。

## 可执行的对照

依次列全部尝试、任务合格、窗口内可见、满足特征要求、成功决策。分组记录每步退出原因。按训练过滤开关与测试过滤开关构造四格。

## 报告与判退条件

保留合格样本总体结果和共同可见子集的配对比较。若删除短流后分数升而覆盖下降，单列样本选择贡献。

[[flow-statistics]] · [[prefix-budget]]
