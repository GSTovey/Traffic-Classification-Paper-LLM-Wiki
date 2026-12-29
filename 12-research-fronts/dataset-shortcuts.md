---
type: research-front
synthesized_by: "维护者（本轮明确批准），Codex 核对原文"
last_synthesized: "2026-12-28"
question: "隐藏地址后，包长分类是否仍依赖平台？"
status: insufficient_evidence
synthesis_state: signed
synthesis_claim_ids: ["CLM-0801", "CLM-0806"]
synthesis_evidence_ids: ["EV-20261228-0801-F", "EV-20261228-0801-U", "EV-20261228-0806"]
created: "2026-12-28"
last_updated: "2026-12-28"
---
# 采集平台与类别捷径

## 当前研究认识

**证据不足。** 在 TunnelEye 复核的样本里，ACK 长度与平台有关。Sweet Danger 的同流隔离与字段扰动只检验连接身份线索。两者均未固定请求后交叉交换平台和类别。

平台依赖是否仍存在，须看同一分类器在平台互换前后的错误及 ACK 对照。仅能预测环境不足以确认模型依赖它。

**相邻实验及其适用范围**

- CLM-0801　Sweet Danger 表 4–5，TLS-120 单包预测。ET-BERT 按包、按流划分的 macro-F1 在冻结时为 10.2% 和 6.7%，允许微调时为 96.8% 和 21.5%。（EV-20261228-0801-F、EV-20261228-0801-U）
- CLM-0806　Sweet Danger 表 6，TLS-120 未冻结、按包划分时，原始、仅测试端和训练测试两端处理标识字段的 accuracy 依次为 97.4%、19.5%、52.2%。（EV-20261228-0806）

## 相邻研究与证据边界

方向针对本页问题。强度描述可识别的比较范围，不作质量评分。

| 年份 | 论文与原文 | 方向、设计与限制 |
| --- | --- | --- |
| 2025 | [[03-paper-notes/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification\|Sweet Danger]] [[00-inbox/PDFs/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification.pdf#page=10\|p. 10]] | 中性，控制划分和字段，平台仍未留出 |
| 2026 | [[03-paper-notes/2026-TNSM-TunnelEye_An_Explainable_Framework_for_Real-Time_Detection_of_Malicious_DoH_Traffic_in_High-Speed_Backbone_Networks\|TunnelEye]] [[00-inbox/PDFs/2026-TNSM-TunnelEye_An_Explainable_Framework_for_Real-Time_Detection_of_Malicious_DoH_Traffic_in_High-Speed_Backbone_Networks.pdf#page=17\|p. 17]] | 支持存在平台线索，ACK 众数溯源，未交叉平台与类别 |
| 2026 | [[03-paper-notes/2026-arXiv-Bias_in_the_Shadows__Explore_Shortcuts_in_Encrypted_Network_Traffic_Classification\|Bias in the Shadows]] [[00-inbox/PDFs/2026-arXiv-Bias_in_the_Shadows__Explore_Shortcuts_in_Encrypted_Network_Traffic_Classification.pdf#page=7\|p. 7]] | 支持环境敏感性，图 4 的带宽与扰动一起变化 |

## 研究空白与反证

详见页首的限定结论和 [[signoff-20261228|签审依据]]。

## Auto Research 指引

按上表对齐任务与分母，再补充独立证据。[[16-research-problems/environment-crossing|隐藏地址后，包长分类是否仍依赖平台？]]

## 历次判断

2026-12-28 签审，证据不足。[[signoff-history-20261228|记录]]。
