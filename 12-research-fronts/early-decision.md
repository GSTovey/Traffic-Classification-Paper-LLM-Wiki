---
type: research-front
synthesized_by: "维护者（本轮明确批准），Codex 核对原文"
last_synthesized: "2026-12-28"
question: "提前判断能否在同一误报预算下节约实际等待？"
status: insufficient_evidence
synthesis_state: signed
synthesis_claim_ids: []
synthesis_evidence_ids: []
created: "2026-12-28"
last_updated: "2026-12-28"
---
# 有限观测与早期决策

## 当前研究认识

**证据不足。** 固定包数、加载进度和实际等待时间无法互换。按完整时长截断的离线片段在决策时未必可实现。活动真值也不直接给出逐流真值。

缺少共同起点、全程误报预算和未决分母的配对等待结果。即使成功样本更快，也不能推断所有合格访问受益。

目前没有直接测量同一误报预算下全体合格访问等待时间的已审命题。原文定位见下方四项相邻研究。

## 相邻研究与证据边界

方向针对本页问题。强度描述可识别的比较范围，不作质量评分。

| 年份 | 论文与原文 | 方向、设计与限制 |
| --- | --- | --- |
| 2024 | [[03-paper-notes/2024-CCS-Robust_and_reliable_early-stage_website_fingerprinting_attacks_via_spatial-temporal_distribution_analysis\|Holmes]] [[00-inbox/PDFs/2024-CCS-Robust_and_reliable_early-stage_website_fingerprinting_attacks_via_spatial-temporal_distribution_analysis.pdf#page=10\|p. 10]] | 支持按进度评价，图 8 的进度不等于固定秒数 |
| 2026 | [[03-paper-notes/2026-IWQoS-Few-Packet_Traffic_Classification_under_Dynamic_Network_Conditions\|POC-FPC]] [[00-inbox/PDFs/2026-IWQoS-Few-Packet_Traffic_Classification_under_Dynamic_Network_Conditions.pdf#page=6\|p. 6]] | 支持按包数对照，同流分组，未量化实际等待 |
| 2026 | [[03-paper-notes/2026-TIFS-Early-Stage_Detection_of_Encrypted_Malware_Traffic_via_Multi-Flow_Temporal_Graph_Learning\|早期恶意流多流图]] [[00-inbox/PDFs/2026-TIFS-Early-Stage_Detection_of_Encrypted_Malware_Traffic_via_Multi-Flow_Temporal_Graph_Learning.pdf#page=3\|p. 3]] | 中性，完整时长定义的片段需要因果触发复核 |
| 2026 | [[03-paper-notes/2026-USENIX-Tracegram__Framing_Trace-Level_Traffic_Analysis_with_Temporally-Aware_Multiple_Instance_Learning\|Tracegram]] [[00-inbox/PDFs/2026-USENIX-Tracegram__Framing_Trace-Level_Traffic_Analysis_with_Temporally-Aware_Multiple_Instance_Learning.pdf#page=4\|p. 4]] | 中性，活动级标注，不能直接转成逐流等待时间 |

## 研究空白与反证

详见页首的限定结论和 [[signoff-20261228|签审依据]]。

## Auto Research 指引

先核实配对样本和原始观测范围。[[16-research-problems/stopping-cost|提前判断能否在同一误报预算下节约实际等待？]]

## 历次判断

2026-12-28 签审，证据不足。[[signoff-history-20261228|记录]]。
