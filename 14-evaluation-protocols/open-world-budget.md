---
type: evaluation-protocol
entity_id: evaluation-protocol/open-world-budget
created: 2026-12-28
status: pending_review
---
# 固定阈值、误报单位与开放世界

[[00-dashboard/research-workbench|研究工作台]] · 研究草案，论文结果依原文版本，建议的检验尚未实施。

## 论文如何比较

[[03-paper-notes/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions|NestTor]] [[00-inbox/PDFs/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions.pdf#page=16|p. 16]] 表 VI 的固定门控和连续乘积分数扫描采用不同规则。[[03-paper-notes/2026-TON-FlowETC__Behavioral_Modeling_and_Adaptive_Decision_for_Encrypted_Traffic_Classification|FlowETC]] [[00-inbox/PDFs/2026-TON-FlowETC__Behavioral_Modeling_and_Adaptive_Decision_for_Encrypted_Traffic_Classification.pdf#page=16|p. 16]] 用未标注流估计上界。[[03-paper-notes/2026-CCS-RT-MD__Host-Centric_Real-Time_Detection_of_Multi-Domain_DNS_Data_Exfiltration|RT-MD]] p. 10（本地存档） 表 2 按主机，[[03-paper-notes/2026-CCS-Brewing_Under_Pressure__More_Realistic_Tor_Flow_Correlation_Considering_Low_FPRs|ESPRESSO]] p. 9（本地存档） 按候选对。

## 可执行的对照

先写负例单位、目标基率和可用标签。独立校准集确定阈值，冻结后报告目标 FP/N、TP/N、超时数与阈值来源。分数扫描另列。

## 报告与判退条件

阳性预测值依赖实际基率。共享主体的候选对按主体分组估计区间。零误报提供独立性假设和上界，不能宣称风险为零。

[[appsniffer]] · [[nesttor-benchmark]] · [[threshold-transfer]]
