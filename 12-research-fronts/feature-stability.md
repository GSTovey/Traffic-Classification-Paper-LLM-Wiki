---
type: research-front
synthesized_by: "维护者（本轮明确批准），Codex 核对原文"
last_synthesized: "2026-12-28"
question: "重组到交互单元能否缓解分段变化？"
status: insufficient_evidence
synthesis_state: signed
synthesis_claim_ids: ["CLM-0606", "CLM-0401"]
synthesis_evidence_ids: ["EV-V2-NEST-LATER-RESEGMENT", "EV-V2-MM4FLOW-MODAL"]
created: "2026-12-28"
last_updated: "2026-12-28"
---
# 判别特征的稳定性

## 当前研究认识

**证据不足。** 重分段会改变 NestTor 确认集表现。ADU 恢复引入了真实单元长度监督，MM4flow 则比较两类输入。几项实验均未直接比较同次访问的原始包与估计 ADU 在相同截止时刻的稳定性。

须计入估计失败样本及额外等待。只有真值单元有效时，仍不能确认可部署的恢复方法有效。

**相邻实验及其适用范围**

- CLM-0606　NestTor Table V 的 23,374 条后来采集流上二类 macro-F1 为 88.50%。Fig. 8 的确认集 512 B 重分段条件为 71.45%。（EV-V2-NEST-LATER-RESEGMENT）
- CLM-0401　MM4flow 的 SFT 单视图对照在 DataCon2021-p2 上给出包长 0.8999、字节 0.0125 的 F1，在 Browser 上分别是 0.8580、0.9903。（EV-V2-MM4FLOW-MODAL）

## 相邻研究与证据边界

方向针对本页问题。强度描述可识别的比较范围，不作质量评分。

| 年份 | 论文与原文 | 方向、设计与限制 |
| --- | --- | --- |
| 2025 | [[03-paper-notes/2025-CCS-MM4flow__A_Pre-trained_Multi-modal_Model_for_Versatile_Network_Traffic_Analysis\|MM4flow]] [[00-inbox/PDFs/2025-CCS-MM4flow__A_Pre-trained_Multi-modal_Model_for_Versatile_Network_Traffic_Analysis.pdf#page=12\|p. 12]] | 中性，表 3 中单视图相对排序随任务改变 |
| 2026 | [[03-paper-notes/2026-TDSC-Ultimate_Encrypted_Traffic_Feature_Engineering_HTTPS_Encrypted_Traffic_Classification_Using_Restored_Application_Data_Unit_Length\|ADU 恢复]] [[00-inbox/PDFs/2026-TDSC-Ultimate_Encrypted_Traffic_Feature_Engineering_HTTPS_Encrypted_Traffic_Classification_Using_Restored_Application_Data_Unit_Length.pdf#page=8\|p. 8]] | 支持恢复单元的可行性，有额外监督 |
| 2026 | [[03-paper-notes/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions\|NestTor]] [[00-inbox/PDFs/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions.pdf#page=15\|p. 15]] | 支持分段敏感，图 8 为同一确认集扰动 |

## 研究空白与反证

详见页首的限定结论和 [[signoff-20261228|签审依据]]。

## Auto Research 指引

按上表对齐任务与分母，再补充独立证据。[[16-research-problems/feature-invariance|重组到交互单元能否缓解分段变化？]]

## 历次判断

2026-12-28 签审，证据不足。[[signoff-history-20261228|记录]]。
