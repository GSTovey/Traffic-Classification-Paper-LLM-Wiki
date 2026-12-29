---
type: feature
entity_id: feature/transform-domain
created: 2026-12-28
status: pending_review
---
# 频域与变换表示

[[00-dashboard/research-workbench|研究工作台]] · 研究草案，论文结果依原文版本，建议的检验尚未实施。

## 信号如何产生

同一序列的频域变换依赖采样、填充和截断。[[03-paper-notes/2026-CCS-Frequency-Domain_Mixing_Data_Augmentation_for_Malicious_Traffic_Detection|频域混合]] [[00-inbox/PDFs/2026-CCS-Frequency-Domain_Mixing_Data_Augmentation_for_Malicious_Traffic_Detection.pdf#page=10|p. 10]] 表 2 在 D2 的 LSTM 设置下，训练增强同时改变 F1 与误报率。

## 最小对照

区分只换表示、只换训练样本、二者同时变化。比较原始序列、幅度谱与相位扰动，匹配样本量、长度和阈值选择权限。

## 何时失效

F1 从 0.3865 到 0.9182 时 FPR 从 0.0006 到 0.0045。该结果不足以证明固定低误报预算下仍有收益。

[[matched-ablation]] · [[open-world-budget]]
