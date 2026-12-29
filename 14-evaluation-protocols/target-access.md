---
type: evaluation-protocol
entity_id: evaluation-protocol/target-access
created: 2026-12-28
status: pending_review
---
# 跨域时允许使用哪些信息

[[00-dashboard/research-workbench|研究工作台]] · 研究草案，论文结果依原文版本，建议的检验尚未实施。

## 论文如何比较

[[03-paper-notes/2026-TON-Learning_Invariant_Website_Fingerprints_Across_Heterogeneous_Encrypted_Proxy_Environments|X-EPRINT]] p. 13（本地存档） 区分未知目标与少样本。[[03-paper-notes/2026-TDSC-AURORA-ETC__Lifelong_Encrypted_Traffic_Classification_Through_Self-Supervised_Pretraining_and_AutoML-Guided_Adaptation|AURORA-ETC]] p. 13（本地存档） 表 III 按顺序窗口更新。[[03-paper-notes/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions|NestTor]] [[00-inbox/PDFs/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions.pdf#page=15|p. 15]] 表 IV 使用目标 Pure Proxy 校准。

## 可执行的对照

分别登记源域验证、目标无标签统计、已知负类、目标正负标签和可更新参数。按时序确定何时能看到标签，冻结后窗测试。

## 报告与判退条件

对比源模型、仅更新阈值、仅更新表示、两者都更新。每格标注标签量、更新时间与测试是否参与选择。W24 的序号不能换算成自然周。

[[domain-shift-adaptation]] · [[decision-or-representation]]
