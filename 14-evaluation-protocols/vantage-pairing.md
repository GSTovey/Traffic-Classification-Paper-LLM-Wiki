---
type: evaluation-protocol
entity_id: evaluation-protocol/vantage-pairing
created: 2026-12-28
status: pending_review
---
# 观测位置与活动配对

[[00-dashboard/research-workbench|研究工作台]] · 研究草案，论文结果依原文版本，建议的检验尚未实施。

## 论文如何比较

[[03-paper-notes/2023-S&P-Robust_Multi-tab_Website_Fingerprinting_Attacks_in_the_Wild|ARES]] [[00-inbox/PDFs/2023-S&P-Robust_Multi-tab_Website_Fingerprinting_Attacks_in_the_Wild.pdf#page=12|p. 12]] 图 12 提供桥端任务结果。[[03-paper-notes/2026-NDSS-CELLSHIFT__RTT-Aware_Trace_Transduction_for_Real-World_Website_Fingerprinting|CellShift]] [[00-inbox/PDFs/2026-NDSS-CELLSHIFT__RTT-Aware_Trace_Transduction_for_Real-World_Website_Fingerprinting.pdf#page=10|p. 10]] 表 I 在自有访问的同一电路两端配对。前者证明一个位置的可测性，后者才能直接估计同次活动的点间差。

## 可执行的对照

分四列登记威胁模型声明、实际接口、配对依据、任务验证。活动 ID 仅作真值，逐层统计可见、成功关联以及一对多关系。

## 报告与判退条件

配对集给差值，全体活动另报留存和漏失原因。观测变换误差、下游任务损失分别统计。配对失败与类别相关时不能只分析成功对。

[[gtt23]] · [[vantage-transfer]]
