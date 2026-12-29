---
type: research-front
synthesized_by: "维护者（本轮明确批准），Codex 核对原文"
last_synthesized: "2026-12-28"
question: "换观测点造成的损失来自样本消失还是信号改变？"
status: insufficient_evidence
synthesis_state: signed
synthesis_claim_ids: ["CLM-0709"]
synthesis_evidence_ids: ["EV-20261207-0709"]
created: "2026-12-28"
last_updated: "2026-12-28"
---
# 观测位置与信息可见性

## 当前研究认识

**证据不足。** 桥端任务成绩、真实出口、双侧配对和转换入口给出了四种不同观测。CellShift 表 I 的编辑距离以 31,680 条电路为比较单位，不能据此分解全部活动上的任务损失。

先列全部活动的两侧可见情况，再在共同样本上比较任务误差。由 GTT23 派生的多份数据不可重复计作独立采集。

**相邻实验及其适用范围**

- CLM-0709　ESPRESSO 在 GTTCorr-All 的 ROC 上于候选对 FPR 10⁻⁵ 处报告 TPR 0.660（阈值协议）和 0.880（MLP 协议），该测试入口侧为转换轨迹。（EV-20261207-0709）

## 相邻研究与证据边界

方向针对本页问题。强度描述可识别的比较范围，不作质量评分。

| 年份 | 论文与原文 | 方向、设计与限制 |
| --- | --- | --- |
| 2023 | [[03-paper-notes/2023-S&P-Robust_Multi-tab_Website_Fingerprinting_Attacks_in_the_Wild\|ARES]] [[00-inbox/PDFs/2023-S&P-Robust_Multi-tab_Website_Fingerprinting_Attacks_in_the_Wild.pdf#page=12\|p. 12]] | 中性，桥端实测，未隔离位置单因素 |
| 2026 | [[03-paper-notes/2026-PAM-A_Measurement_of_Genuine_Tor_Traces_for_Realistic_Website_Fingerprinting\|GTT23]] [[00-inbox/PDFs/2026-PAM-A_Measurement_of_Genuine_Tor_Traces_for_Realistic_Website_Fingerprinting.pdf#page=10\|p. 10]] | 中性，实际出口数据，未形成同一活动的双点比较 |
| 2026 | [[03-paper-notes/2026-NDSS-CELLSHIFT__RTT-Aware_Trace_Transduction_for_Real-World_Website_Fingerprinting\|CellShift]] [[00-inbox/PDFs/2026-NDSS-CELLSHIFT__RTT-Aware_Trace_Transduction_for_Real-World_Website_Fingerprinting.pdf#page=10\|p. 10]] | 支持配对可行，表 I 以实测配对检验转换误差 |
| 2026 | [[03-paper-notes/2026-CCS-Brewing_Under_Pressure__More_Realistic_Tor_Flow_Correlation_Considering_Low_FPRs\|ESPRESSO]] p. 9（本地存档） | 中性，入口为转换结果，指标按候选对 |

## 研究空白与反证

详见页首的限定结论和 [[signoff-20261228|签审依据]]。

## Auto Research 指引

先核实配对样本和原始观测范围。[[16-research-problems/vantage-transfer|换观测点造成的损失来自样本消失还是信号改变？]]

## 历次判断

2026-12-28 签审，证据不足。[[signoff-history-20261228|记录]]。
