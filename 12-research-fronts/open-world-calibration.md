---
type: research-front
synthesized_by: "维护者（本轮明确批准），Codex 核对原文"
last_synthesized: "2026-12-28"
question: "源域低误报阈值能否跨背景维持？"
status: insufficient_evidence
synthesis_state: signed
synthesis_claim_ids: ["CLM-0604", "CLM-0605", "CLM-0704", "CLM-0709", "CLM-0805"]
synthesis_evidence_ids: ["EV-V2-NEST-FROZEN-FPR", "EV-V2-NEST-SWEPT-FPR", "EV-20261207-0704", "EV-20261207-0709", "EV-20261228-0805"]
created: "2026-12-28"
last_updated: "2026-12-28"
---
# 开放世界与低误报检测

## 当前研究认识

**证据不足。** NestTor 固定规则与扫描点分属不同决策协议。主机、候选对和未标注流的分母不能代入同一误报承诺。

需在独立背景冻结同一规则并按同一单位报告 FP/N。先分解背景构成和组内错误率的变化。

**相邻实验及其适用范围**

- CLM-0604　NestTor Table VI 的 Confirmatory 行中，冻结 AND 对 11,131 条异质背景流产生 350 次误报，FPR 3.14%，对另列的 900 条确认 ToP 检出 894 条，TPR 99.33%。（EV-V2-NEST-FROZEN-FPR）
- CLM-0605　NestTor Table VI 的三个描述性工作点来自连续乘积分数扫阈值，FPR 0.99%、0.10%、0.01% 分别对应确认 ToP TPR 94.44%、86.22%、72.33%。（EV-V2-NEST-SWEPT-FPR）
- CLM-0704　RT-MD 在 GraphTunnel 混合背景、目标 FPR 0.001 的校准条件下，Table 2 报告主机级 TPR 0.9474 与实测 FPR 0.0007。（EV-20261207-0704）
- CLM-0709　ESPRESSO 在 GTTCorr-All 的 ROC 上于候选对 FPR 10⁻⁵ 处报告 TPR 0.660（阈值协议）和 0.880（MLP 协议），该测试入口侧为转换轨迹。（EV-20261207-0709）
- CLM-0805　FlowETC 在校园部署表 VIII 的三个参数设置下，未标注流的 UB-FPR 依次为 4.6%、0.9%、0.6%。仅按作者上界定义解释。（EV-20261228-0805）

## 相邻研究与证据边界

方向针对本页问题。强度描述可识别的比较范围，不作质量评分。

| 年份 | 论文与原文 | 方向、设计与限制 |
| --- | --- | --- |
| 2026 | [[03-paper-notes/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions\|NestTor]] [[00-inbox/PDFs/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions.pdf#page=16\|p. 16]] | 支持分开评估，表 VI 有固定计数与扫描点，缺跨域阈值复验 |
| 2026 | [[03-paper-notes/2026-CCS-RT-MD__Host-Centric_Real-Time_Detection_of_Multi-Domain_DNS_Data_Exfiltration\|RT-MD]] p. 10（本地存档） | 中性，主机级校准预算与实测误报分开 |
| 2026 | [[03-paper-notes/2026-CCS-Brewing_Under_Pressure__More_Realistic_Tor_Flow_Correlation_Considering_Low_FPRs\|ESPRESSO]] p. 9（本地存档） | 中性，入口为转换结果，指标按候选对 |
| 2027 | [[03-paper-notes/2026-TON-FlowETC__Behavioral_Modeling_and_Adaptive_Decision_for_Encrypted_Traffic_Classification\|FlowETC]] [[00-inbox/PDFs/2026-TON-FlowETC__Behavioral_Modeling_and_Adaptive_Decision_for_Encrypted_Traffic_Classification.pdf#page=16\|p. 16]] | 中性，表 VIII 为未标注分母的上界 |

## 研究空白与反证

详见页首的限定结论和 [[signoff-20261228|签审依据]]。

## Auto Research 指引

按上表对齐任务与分母，再补充独立证据。[[16-research-problems/threshold-transfer|源域低误报阈值能否跨背景维持？]]

## 历次判断

2026-12-28 签审，证据不足。[[signoff-history-20261228|记录]]。
