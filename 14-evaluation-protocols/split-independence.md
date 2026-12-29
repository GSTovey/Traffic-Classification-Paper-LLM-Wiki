---
type: evaluation-protocol
entity_id: evaluation-protocol/split-independence
created: 2026-12-28
status: pending_review
---
# 划分单位、预测单位与样本独立性

[[00-dashboard/research-workbench|研究工作台]] · 研究草案，论文结果依原文版本，建议的检验尚未实施。

## 论文如何比较

[[03-paper-notes/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification|Sweet Danger]] [[00-inbox/PDFs/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification.pdf#page=9|p. 9]] 表 4 与 [[03-paper-notes/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification|Sweet Danger]] [[00-inbox/PDFs/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification.pdf#page=10|p. 10]] 表 5 均做包预测。按流划分只改变分组，不能把输出单位记成流。[[03-paper-notes/2026-IWQoS-Few-Packet_Traffic_Classification_under_Dynamic_Network_Conditions|POC-FPC]] [[00-inbox/PDFs/2026-IWQoS-Few-Packet_Traffic_Classification_under_Dynamic_Network_Conditions.pdf#page=6|p. 6]] 同流片段留在同一侧。

## 可执行的对照

从原始抓包标识依次追到活动、连接、流段与窗口。先按要外推的最大单位划分，再开窗、采样、拟合归一化。双向记录与重放副本继承父组。

## 报告与判退条件

列训练与测试的父组交集、独立站点数及类支持。流互斥仍可能共享访问和终端，无法证明设备外推。

[[cstnet-tls13]] · [[dataset-shortcuts]]
