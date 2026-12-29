---
type: dataset
entity_id: dataset/ustc-tfc
created: 2026-12-28
status: pending_review
---
# USTC-TFC 2016 的协议组成

[[00-dashboard/research-workbench|研究工作台]] · 研究草案，论文结果依原文版本，建议的检验尚未实施。

## 来源、单位与版本

[[03-paper-notes/2025-S&P-SoK_Decoding_the_Enigma_of_Encrypted_Network_Traffic_Classifiers|SoK Enigma]] [[00-inbox/PDFs/2025-S&P-SoK_Decoding_the_Enigma_of_Encrypted_Network_Traffic_Classifiers.pdf#page=8|p. 8]] §5.1.3 报告复核语料中未加密会话占 94.7%。[[03-paper-notes/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification|Sweet Danger]] [[00-inbox/PDFs/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification.pdf#page=9|p. 9]] 表 3 对 USTC 分别列二分类和应用任务。标签粒度和协议组成是两条独立轴。

## 原文对照与谱系

[[03-paper-notes/2026-INFOCOM-HF-Transformer__A_Non-Pretrained_Encrypted_Network_Traffic_Classification_Model_Based_on_Packet_Header_Fields|HF-Transformer]] [[00-inbox/PDFs/2026-INFOCOM-HF-Transformer__A_Non-Pretrained_Encrypted_Network_Traffic_Classification_Model_Based_on_Packet_Header_Fields.pdf#page=8|p. 8]] 表 III 中 Dataset III 对应 USTC-TFC，Dataset II 才是 CSTNET-TLS1.3。两列的协议条件与标签空间不同。

## 复用前检查

按协议识别依据、类和原始抓包统计保留率，未知协议单列。先检验同协议子集两类是否都有样本，再讨论去载荷后还有哪些信号。

[[cohort-retention]] · [[field-visibility]]
