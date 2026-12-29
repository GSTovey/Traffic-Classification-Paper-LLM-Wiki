---
type: feature
entity_id: feature/graph-structure
created: 2026-12-28
status: pending_review
---
# 图结构、邻居与跨集合信息

[[00-dashboard/research-workbench|研究工作台]] · 研究草案，论文结果依原文版本，建议的检验尚未实施。

## 信号如何产生

[[03-paper-notes/2025-NIPS-Self-Supervised_Learning_of_Graph_Representations_for_Network_Intrusion_Detection|GraphIDS]] [[00-inbox/PDFs/2025-NIPS-Self-Supervised_Learning_of_Graph_Representations_for_Network_Intrusion_Detection.pdf#page=9|p. 9]] 的 v2/v3 同时涉及特征与聚合。[[03-paper-notes/2026-TIFS-BPF-DAG__Byte-Packet-Flow_Features_Fusion_via_Dynamic_Attributed_Graph_for_Reliable_Encrypted_Traffic_Classification|BPF-DAG]] [[00-inbox/PDFs/2026-TIFS-BPF-DAG__Byte-Packet-Flow_Features_Fusion_via_Dynamic_Attributed_Graph_for_Reliable_Encrypted_Traffic_Classification.pdf#page=11|p. 11]] 表 VIII 在 ISCX-VPN 上分别去掉时间与拓扑信息。

## 最小对照

声明节点、边、时间边界及建图时刻。比较无边、保度重连、仅历史边，并在独立分区内重建图。

## 何时失效

若邻居来自测试未来或共享标签实体，比较改变了信息权限。图消融须与同输入的统计聚合比较，才能判断结构贡献。

[[cse-cic-ids2018]] · [[target-access]]
