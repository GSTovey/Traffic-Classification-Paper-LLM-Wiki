---
type: feature
entity_id: feature/field-visibility
created: 2026-12-28
status: pending_review
---
# 协议字段与身份线索

[[00-dashboard/research-workbench|研究工作台]] · 研究草案，论文结果依原文版本，建议的检验尚未实施。

## 信号如何产生

显式地址、序号、时间戳、窗口值承担不同协议功能。[[03-paper-notes/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification|Sweet Danger]] [[00-inbox/PDFs/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification.pdf#page=10|p. 10]] 表 6 检查隐式流标识，[[03-paper-notes/2026-arXiv-Bias_in_the_Shadows__Explore_Shortcuts_in_Encrypted_Network_Traffic_Classification|Bias in the Shadows]] [[00-inbox/PDFs/2026-arXiv-Bias_in_the_Shadows__Explore_Shortcuts_in_Encrypted_Network_Traffic_Classification.pdf#page=7|p. 7]] 图 4 检查网络条件敏感性。

## 最小对照

分别做字段独用、两侧剔除重训、仅测试扰动、按设备留出。IP、端口、时间和序列字段逐组控制，并检验派生量能否重建。

## 何时失效

字段能预测环境不等于分类器用它决策。还需打破标签与环境关联，并检查同一模型的错误变化。

[[dataset-shortcuts]] · [[split-independence]]
