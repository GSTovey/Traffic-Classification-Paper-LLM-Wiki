---
type: evaluation-protocol
entity_id: evaluation-protocol/matched-ablation
created: 2026-12-28
status: pending_review
---
# 消融实验的可归因范围

[[00-dashboard/research-workbench|研究工作台]] · 研究草案，论文结果依原文版本，建议的检验尚未实施。

## 论文如何比较

[[03-paper-notes/2022-WWW-ET-BERT__A_Contextualized_Datagram_Representation_with_Pre-training_Transformers_for_Encrypted_Traffic_Classification|ET-BERT]] [[00-inbox/PDFs/2022-WWW-ET-BERT__A_Contextualized_Datagram_Representation_with_Pre-training_Transformers_for_Encrypted_Traffic_Classification.pdf#page=7|p. 7]] 去预训练，[[03-paper-notes/2025-ESA-MET-LLM__Enhancing_Large_Language_Models_for_Malicious_Encrypted_Traffic_Detection|MET-LLM]] [[00-inbox/PDFs/2025-ESA-MET-LLM__Enhancing_Large_Language_Models_for_Malicious_Encrypted_Traffic_Detection.pdf#page=11|p. 11]] 换 tokenizer，[[03-paper-notes/2026-TIFS-BPF-DAG__Byte-Packet-Flow_Features_Fusion_via_Dynamic_Attributed_Graph_for_Reliable_Encrypted_Traffic_Classification|BPF-DAG]] [[00-inbox/PDFs/2026-TIFS-BPF-DAG__Byte-Packet-Flow_Features_Fusion_via_Dynamic_Attributed_Graph_for_Reliable_Encrypted_Traffic_Classification.pdf#page=11|p. 11]] 去时序或换融合算子。每项干预改变的资源不同。

## 可执行的对照

固定原始样本、截止时刻、可用字段、标签预算和调参次数。先列实际改变的模块，再核对参数量、有效字节、序列长度和计算成本。

## 报告与判退条件

同时报告简单基线及最强单视图。测试端单独遮蔽只能说明敏感性；两侧处理后重新训练才测替代学习能力。输入覆盖改变时缩小因果解释。

[[token-coverage]] · [[feature-invariance]]
