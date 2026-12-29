---
type: evaluation-protocol
entity_id: evaluation-protocol/prefix-budget
created: 2026-12-28
status: pending_review
---
# 有限前缀与提前决策

[[00-dashboard/research-workbench|研究工作台]] · 研究草案，论文结果依原文版本，建议的检验尚未实施。

## 论文如何比较

[[03-paper-notes/2026-IWQoS-Few-Packet_Traffic_Classification_under_Dynamic_Network_Conditions|POC-FPC]] [[00-inbox/PDFs/2026-IWQoS-Few-Packet_Traffic_Classification_under_Dynamic_Network_Conditions.pdf#page=6|p. 6]] 用 K=6、10、15、20 测包预算。[[03-paper-notes/2024-CCS-Robust_and_reliable_early-stage_website_fingerprinting_attacks_via_spatial-temporal_distribution_analysis|Holmes]] [[00-inbox/PDFs/2024-CCS-Robust_and_reliable_early-stage_website_fingerprinting_attacks_via_spatial-temporal_distribution_analysis.pdf#page=10|p. 10]] 对照页面加载进度。[[03-paper-notes/2026-TIFS-Early-Stage_Detection_of_Encrypted_Malware_Traffic_via_Multi-Flow_Temporal_Graph_Learning|早期恶意流多流图]] [[00-inbox/PDFs/2026-TIFS-Early-Stage_Detection_of_Encrypted_Malware_Traffic_via_Multi-Flow_Temporal_Graph_Learning.pdf#page=3|p. 3]] 按完整时长构造早期片段。相同百分比未必对应相同等待时间。

## 可执行的对照

预先固定起点和截止时间，分别按秒、包数与字节数计量。在线触发只读已经到达的数据。依赖最终长度的进度指标单独标为事后计算。

## 报告与判退条件

给出全体合格活动的累计检出、误报、未决、截止前结束比例与耗时分位数。与同一误报预算的固定窗口比较。未检出不能从耗时分母消失。

[[early-decision]] · [[stopping-cost]]
