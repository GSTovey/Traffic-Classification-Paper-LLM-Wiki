---
type: dataset
entity_id: dataset/cstnet-tls13
created: 2026-12-28
status: pending_review
---
# CSTNET-TLS 1.3 与 TLS-120

[[00-dashboard/research-workbench|研究工作台]] · 研究草案，论文结果依原文版本，建议的检验尚未实施。

## 来源、单位与版本

[[03-paper-notes/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification|Sweet Danger]] [[00-inbox/PDFs/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification.pdf#page=9|p. 9]] 表 3–4 的样本为包，按流划分限定哪些包可共用训练与测试来源。[[03-paper-notes/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification|Sweet Danger]] [[00-inbox/PDFs/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification.pdf#page=10|p. 10]] 表 5–6 分开考察划分、训练状态和字段干预。

## 原文对照与谱系

同样写 TLS-120，[[03-paper-notes/2026-arXiv-Where_Do_Flow_Semantics_Reside__A_Protocol-Native_Tabular_Pretraining_Paradigm_for_Encrypted_Traffic_Classification|FlowSem-MAE]] [[00-inbox/PDFs/2026-arXiv-Where_Do_Flow_Semantics_Reside__A_Protocol-Native_Tabular_Pretraining_Paradigm_for_Encrypted_Traffic_Classification.pdf#page=6|p. 6]] 表 2 的冻结表征和 [[03-paper-notes/2026-INFOCOM-HF-Transformer__A_Non-Pretrained_Encrypted_Network_Traffic_Classification_Model_Based_on_Packet_Header_Fields|HF-Transformer]] [[00-inbox/PDFs/2026-INFOCOM-HF-Transformer__A_Non-Pretrained_Encrypted_Network_Traffic_Classification_Model_Based_on_Packet_Header_Fields.pdf#page=8|p. 8]] 表 III 的包头监督结果有不同学习条件。不能跨论文相减估算预训练收益。

## 复用前检查

先对齐标签词表、平衡策略、连接 ID、字段遮蔽及训练状态，接着检查同站点重复访问和客户端来源。详见 [[evidence-review-20261228#四格复核]]。

[[split-independence]] · [[matched-ablation]]
