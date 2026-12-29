---
type: research-front-index
created: "2026-06-21"
updated: "2026-12-28"
---

# Research Fronts Index

本页面索引所有活跃的研究前沿追踪。

## 当前前沿

| 前沿 | 状态 | 最新签审 |
| --- | --- | --- |
| [[multimodal-fusion-strategy]] | `conditional_support` | 2026-11-18 |
| [[payload-learnability]] | `insufficient_evidence` | 2026-12-28 |
| [[pretraining-necessity]] | `conditional_support` | 2026-11-18 |
| [[representation-vs-shallow]] | `conditional_support` | 2026-11-18 |
| [[tokenization-optimal]] | `conditional_support` | 2026-11-18 |
| [[tor-over-proxy-low-fpr-detection]] | `insufficient_evidence` | 2026-11-18 |
| [[wf-attack-defense-limit]] | `conditional_support` | 2026-11-18 |
| [[dataset-shortcuts]] | `insufficient_evidence` | 2026-12-28 |
| [[feature-stability]] | `insufficient_evidence` | 2026-12-28 |
| [[observation-transfer]] | `insufficient_evidence` | 2026-12-28 |
| [[domain-shift-adaptation]] | `insufficient_evidence` | 2026-12-28 |
| [[open-world-calibration]] | `insufficient_evidence` | 2026-12-28 |
| [[early-decision]] | `insufficient_evidence` | 2026-12-28 |

状态由维护者签审后更新。`last_synthesized` 是签审日期。证据不足、结论分歧或范围未明均可签审。科研优先级取决于研究问题与验证可行性。命题及审核依据见 [[proposition-index|命题索引]]。


## 历史状态与更新记录

> 以下保留原前沿索引及旧规则，供追溯使用。

## 活跃前沿

| 前沿问题 | 状态 | 核心争论 | 最新证据年份 | 相关论文数 |
|----------|------|----------|------------|-----------|
| [[payload-learnability]] | converging ↓ | 加密 payload 是否存在可学习模式 | 2026 | 23 |
| [[representation-vs-shallow]] | diverging ↔ | 表征学习 vs 浅层模型的真实价值 | 2026 | 24 |
| [[pretraining-necessity]] | diverging ↔ | 预训练范式的必要性边界 | 2026 | 25 |
| [[wf-attack-defense-limit]] | diverging ↔ | WF 攻防的极限与新范式 | 2026 | 25 |
| [[multimodal-fusion-strategy]] | converging ↑ | 多模态融合的最优策略 | 2026 | 15 |
| [[tokenization-optimal]] | diverging ↔ | 流量领域的 tokenization 最优方案 | 2026 | 8 |
| [[tor-over-proxy-low-fpr-detection]] | diverging ↔ | 代理封装和观测变化下的 Tor-over-Proxy 低误报检测条件 | 2026 | 11 |

## 状态说明

| 状态 | 含义 |
|------|------|
| converging ↑ | 共识正在形成，方向明确 |
| converging ↓ | 共识正在形成，但结论偏负面 |
| diverging ↔ | 观点分歧，尚无定论 |
| stale — | 长期无新进展 |

## 与 Auto Research 的关系

> 历史规则。现行研究优先级依据证据缺口、研究目标和验证成本。

研究前沿页面是自动化研究的核心输入：
- **converging** 前沿 → 适合验证性研究、工程化落地
- **diverging** 前沿 → 适合探索性研究、新范式提出
- **stale** 前沿 → 可能存在被忽视的突破口

## 2026-10-26 入库同步

本批34篇论文已登记为各前沿页面的 pending_review 候选证据；现有前沿状态与共识计数保持不变，待人工核验后再升级。

- 2024–2026 四大安全顶会对口论文深度分析覆盖报告（本地） — 28 篇标准论文的 L3 入口与证据边界（2026-11-03）


## 2026-11-18　入库联动

本次向 [[payload-learnability]]、[[multimodal-fusion-strategy]]、[[pretraining-necessity]]、[[representation-vs-shallow]]、[[tokenization-optimal]]、[[tor-over-proxy-low-fpr-detection]] 追加待审核证据。DHOR 与 DHBCorr 的跨论文对照见 [[03-paper-notes/2026-COSINT-北邮时金桥|COSINT 汇报]]。

## 2026-12-07　证据更新

候选证据已登记于 [[pretraining-necessity]]、[[representation-vs-shallow]]、[[tor-over-proxy-low-fpr-detection]]、[[wf-attack-defense-limit]]。逐条审核见 [[00-dashboard/research-review-queue]]。

## 2026-12-08　融合证据入口

[[multimodal-fusion-strategy]] 补登记同源派生特征的消融证据，映射到 [[09-claims/contradictions#2026-12-08　跨论文融合复核|七组跨论文融合关系]]。
