---
type: feature
entity_id: feature/burst-adu
created: 2026-12-28
status: pending_review
---
# Burst、交互结构与应用数据单元

[[00-dashboard/research-workbench|研究工作台]] · 研究草案，论文结果依原文版本，建议的检验尚未实施。

## 信号如何产生

方向连续段依赖超时与交错次序。[[03-paper-notes/2026-TDSC-Ultimate_Encrypted_Traffic_Feature_Engineering_HTTPS_Encrypted_Traffic_Classification_Using_Restored_Application_Data_Unit_Length|ADU 恢复]] [[00-inbox/PDFs/2026-TDSC-Ultimate_Encrypted_Traffic_Feature_Engineering_HTTPS_Encrypted_Traffic_Classification_Using_Restored_Application_Data_Unit_Length.pdf#page=8|p. 8]] 在可获得对应明文监督的条件下从 TLS 长度估计 ADU。[[03-paper-notes/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions|NestTor]] [[00-inbox/PDFs/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions.pdf#page=15|p. 15]] 图 8 另考察重分段。

## 最小对照

同一活动比较原始包、方向段、记录、估计 ADU 与真实 ADU 上限。分开报告恢复误差、无法恢复比例和任务分数。

## 何时失效

复用或并发可能破坏一段对应一条消息的假设。重分段下更稳还须排查额外监督、重组等待和样本筛选。

[[feature-invariance]] · [[matched-ablation]]
