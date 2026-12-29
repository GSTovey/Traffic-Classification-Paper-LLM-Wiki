---
type: dataset
entity_id: dataset/cira-doh
created: 2026-12-28
status: pending_review
---
# CIRA-CIC-DoHBrw-2020 的采集平台

[[00-dashboard/research-workbench|研究工作台]] · 研究草案，论文结果依原文版本，建议的检验尚未实施。

## 来源、单位与版本

[[03-paper-notes/2026-TNSM-TunnelEye_An_Explainable_Framework_for_Real-Time_Detection_of_Malicious_DoH_Traffic_in_High-Speed_Backbone_Networks|TunnelEye]] [[00-inbox/PDFs/2026-TNSM-TunnelEye_An_Explainable_Framework_for_Real-Time_Detection_of_Malicious_DoH_Traffic_in_High-Speed_Backbone_Networks.pdf#page=17|p. 17]] §V-I 报告恶意 DoH 中 88.7% 以 68 字节为包长众数，良性 DoH 中 50.5% 以 66 字节为众数。作者联系到 TCP ACK 和采集平台。

## 原文对照与谱系

[[03-paper-notes/2026-arXiv-Bias_in_the_Shadows__Explore_Shortcuts_in_Encrypted_Network_Traffic_Classification|Bias in the Shadows]] [[00-inbox/PDFs/2026-arXiv-Bias_in_the_Shadows__Explore_Shortcuts_in_Encrypted_Network_Traffic_Classification.pdf#page=7|p. 7]] 图 4 还给出了不同网络条件下窗口和长度字段敏感程度的差异。两项研究干预不同，不能用第二项代替第一项的平台互换实验。

## 复用前检查

按平台和类别交叉计数，分别保留帧长、IP 长度和非空负载长度。若交叉格为空，无法区分平台和标签。删掉统计列仍可能保留可重算它的序列。

[[packet-size-direction]] · [[environment-holdout]]
