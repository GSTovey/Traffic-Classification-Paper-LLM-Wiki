---
type: dataset
entity_id: dataset/iscx-vpn
created: 2026-12-28
status: pending_review
---
# ISCX-VPN 2016 的服务、应用和隧道标签

[[00-dashboard/research-workbench|研究工作台]] · 研究草案，论文结果依原文版本，建议的检验尚未实施。

## 来源、单位与版本

同名语料可按是否经过 VPN、服务或应用预测。[[03-paper-notes/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification|Sweet Danger]] [[00-inbox/PDFs/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification.pdf#page=9|p. 9]] 表 3 分列 VPN-binary、VPN-service、VPN-app，不应合成一个 VPN 分数。

## 原文对照与谱系

[[03-paper-notes/2025-S&P-SoK_Decoding_the_Enigma_of_Encrypted_Network_Traffic_Classifiers|SoK Enigma]] [[00-inbox/PDFs/2025-S&P-SoK_Decoding_the_Enigma_of_Encrypted_Network_Traffic_Classifiers.pdf#page=9|p. 9]] 图 2a 报告其复核版本中未加密会话占 98.9%。[[03-paper-notes/2022-WWW-ET-BERT__A_Contextualized_Datagram_Representation_with_Pre-training_Transformers_for_Encrypted_Traffic_Classification|ET-BERT]] [[00-inbox/PDFs/2022-WWW-ET-BERT__A_Contextualized_Datagram_Representation_with_Pre-training_Transformers_for_Encrypted_Traffic_Classification.pdf#page=7|p. 7]] 表 4 只在 App 上做初始化消融。[[03-paper-notes/2026-INFOCOM-PacketLoom__A_Unified_Preprocessing_Framework_for_Multi-Modal_Network_Traffic_Analysis|PacketLoom]] [[00-inbox/PDFs/2026-INFOCOM-PacketLoom__A_Unified_Preprocessing_Framework_for_Multi-Modal_Network_Traffic_Analysis.pdf#page=5|p. 5]] 的 ET-BERT、YaTC 则是 Service-level 复现。

## 复用前检查

将原始会话、包级样本、流切片分层登记。复用论文样本前核对映射表、过滤与 IP 是否可见。平台与类别的交叉计数未核清时只解释该基准。

[[split-independence]] · [[field-visibility]]
