---
type: research-front
synthesized_by: "维护者（本轮明确批准），Codex 核对原文"
last_synthesized: "2026-12-28"
question: "跨域退化能否只靠调整决策规则恢复？"
status: insufficient_evidence
synthesis_state: signed
synthesis_claim_ids: ["CLM-0603", "CLM-0701", "CLM-0702", "CLM-0705"]
synthesis_evidence_ids: ["EV-V2-NEST-CALIBRATION", "EV-20261207-0701", "EV-20261207-0702", "EV-20261207-0705"]
created: "2026-12-28"
last_updated: "2026-12-28"
---
# 跨域泛化与概念漂移

## 当前研究认识

**证据不足。** 目标负类校准在 NestTor 四折中三升一降。FlowETC 的模块消融、AURORA-ETC 的顺序更新和 X-EPRINT 的目标留出没有固定同一目标访问权限。

仅改规则能否恢复仍缺固定标签和历史预算的决策更新 × 表示更新对照。Trojan 反例排除每折受益，不能证明必须改变表示。

**相邻实验及其适用范围**

- CLM-0603　NestTor Table IV 留一代理用目标 Pure Proxy 校准后，三个代理折的二类 macro-F1 上升，Trojan 从 97.24% 降至 93.60%。VLESS 参加过前置协议审计。（EV-V2-NEST-CALIBRATION）
- CLM-0701　FlowETC 在 Appsniffer 原始侧的 F1 为 0.9242（表 V），分别去掉 PSD、FR 后为 0.9150 和 0.9196（表 VII）。（EV-20261207-0701）
- CLM-0702　在 AURORA-ETC Table III 的共享表征纵向对照中，ISCX-VPN 和 ISCX-Tor 于 W24 的 macro-F1 分别为 93.8% 和 89.5%。（EV-20261207-0702）
- CLM-0705　X-EPRINT 在 CE-450×6 的目标环境完全留出实验中报告平均 F1 0.783，较该实验最强对照高 16.2%。（EV-20261207-0705）

## 相邻研究与证据边界

方向针对本页问题。强度描述可识别的比较范围，不作质量评分。

| 年份 | 论文与原文 | 方向、设计与限制 |
| --- | --- | --- |
| 2026 | [[03-paper-notes/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions\|NestTor]] [[00-inbox/PDFs/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions.pdf#page=15\|p. 15]] | 反对所有代理均受益，表 IV 的 Trojan 方向相反 |
| 2026 | [[03-paper-notes/2026-TDSC-AURORA-ETC__Lifelong_Encrypted_Traffic_Classification_Through_Self-Supervised_Pretraining_and_AutoML-Guided_Adaptation\|AURORA-ETC]] p. 13（本地存档） | 中性，表 III 允许历史更新，无法归因于阈值 |
| 2026 | [[03-paper-notes/2026-TON-Learning_Invariant_Website_Fingerprints_Across_Heterogeneous_Encrypted_Proxy_Environments\|X-EPRINT]] p. 13（本地存档） | 支持区分目标访问，留出软件组合仍可能共享组件 |
| 2027 | [[03-paper-notes/2026-TON-FlowETC__Behavioral_Modeling_and_Adaptive_Decision_for_Encrypted_Traffic_Classification\|FlowETC]] [[00-inbox/PDFs/2026-TON-FlowETC__Behavioral_Modeling_and_Adaptive_Decision_for_Encrypted_Traffic_Classification.pdf#page=15\|p. 15]] | 中性，表 VII 固定流程消融，未隔离跨域阈值变化 |

## 研究空白与反证

详见页首的限定结论和 [[signoff-20261228|签审依据]]。

## Auto Research 指引

按上表对齐任务与分母，再补充独立证据。[[16-research-problems/decision-or-representation|跨域退化能否只靠调整决策规则恢复？]]

## 历次判断

2026-12-28 签审，证据不足。[[signoff-history-20261228|记录]]。
