---
type: dataset
entity_id: dataset/iscx-tor
created: 2026-12-28
status: pending_review
---
# ISCX-Tor 的样本单位与时间窗

[[00-dashboard/research-workbench|研究工作台]] · 研究草案，论文结果依原文版本，建议的检验尚未实施。

## 来源、单位与版本

[[03-paper-notes/2026-IWQoS-Few-Packet_Traffic_Classification_under_Dynamic_Network_Conditions|POC-FPC]] [[00-inbox/PDFs/2026-IWQoS-Few-Packet_Traffic_Classification_under_Dynamic_Network_Conditions.pdf#page=6|p. 6]] 对原始流分层 9∶1 划分，同流片段同组，在有限包预算下比较扰动。[[03-paper-notes/2026-TDSC-AURORA-ETC__Lifelong_Encrypted_Traffic_Classification_Through_Self-Supervised_Pretraining_and_AutoML-Guided_Adaptation|AURORA-ETC]] p. 13（本地存档） 表 III 的 W24 是顺序窗口，任务和输入可见期不同。

## 原文对照与谱系

W24 的 macro-F1 89.5% 对应共享表征设置。该窗口是按样本组织的实验单位，不能当作第 24 个自然周，也不能解释为未知 Tor 背景误报率。

## 复用前检查

保留原始时标及缺失时的排序办法，记录流段到会话的父子关系。需另有自然时间戳才可估计日历漂移。

[[target-access]] · [[prefix-budget]]
