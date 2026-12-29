---
type: feature
entity_id: feature/timing-rtt
created: 2026-12-28
status: pending_review
---
# 到达间隔与跨层 RTT

[[00-dashboard/research-workbench|研究工作台]] · 研究草案，论文结果依原文版本，建议的检验尚未实施。

## 信号如何产生

时差混合发送节奏、路径排队和捕获时钟。[[03-paper-notes/2025-NDSS-The_Discriminative_Power_of_Cross-layer_RTTs_in_Fingerprinting_Proxy_Traffic|跨层 RTT]] [[00-inbox/PDFs/2025-NDSS-The_Discriminative_Power_of_Cross-layer_RTTs_in_Fingerprinting_Proxy_Traffic.pdf#page=5|p. 5]] 图 4 通过应用与传输层的观测差讨论共同路径成分；p.10 的地点实验补充了部署条件。

## 最小对照

固定活动和服务，分层比较路径、时钟精度和采样率。传输层 RTT、应用响应时间及两者差值单列。

## 何时失效

两次观测经过不同队列或服务时间波动时，共同成分抵消的前提变弱。单个位置的表现不证明其他位置仍可见。

[[vantage-pairing]] · [[vantage-transfer]]
