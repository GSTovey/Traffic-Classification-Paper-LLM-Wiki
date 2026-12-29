---
type: dataset
entity_id: dataset/nesttor-benchmark
created: 2026-12-28
status: pending_review
---
# NestTor 的确认集、背景与后采集流

[[00-dashboard/research-workbench|研究工作台]] · 研究草案，论文结果依原文版本，建议的检验尚未实施。

## 来源、单位与版本

[[03-paper-notes/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions|NestTor]] [[00-inbox/PDFs/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions.pdf#page=14|p. 14]] 表 III 确认集含 900 条目标和 1400 条非目标双向流。表 IV 的留一代理实验是否使用目标 Pure Proxy 校准须单列。

## 原文对照与谱系

[[03-paper-notes/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions|NestTor]] [[00-inbox/PDFs/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions.pdf#page=16|p. 16]] 表 V 的 23374 条后来流用于纵向评估。表 VI 另用 11131 条背景，目标召回复用确认集目标流。两项表格不能算两次独立的目标采集。

## 复用前检查

记录域名、抓包批次、代理、条件与观测窗口。固定规则的 350 次误报与连续分数扫描的 1 次误报分开解释。样本来源未对齐时不报告部署精确率。

[[open-world-budget]] · [[target-access]]
