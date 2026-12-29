---
type: feature
entity_id: feature/packet-size-direction
created: 2026-12-28
status: pending_review
---
# 包长与方向

[[00-dashboard/research-workbench|研究工作台]] · 研究草案，论文结果依原文版本，建议的检验尚未实施。

## 信号如何产生

长度可来自帧、IP 包或传输层有效载荷。方向需要稳定的端点定义。[[03-paper-notes/2026-TNSM-TunnelEye_An_Explainable_Framework_for_Real-Time_Detection_of_Malicious_DoH_Traffic_in_High-Speed_Backbone_Networks|TunnelEye]] [[00-inbox/PDFs/2026-TNSM-TunnelEye_An_Explainable_Framework_for_Real-Time_Detection_of_Malicious_DoH_Traffic_in_High-Speed_Backbone_Networks.pdf#page=17|p. 17]] 的 66 / 68 字节 ACK 众数反映采集平台差异的可能性。

## 最小对照

同时构造帧长、非空负载长和只含 ACK 的摘要。跨平台平衡标签，改变分段并保留方向，对比直方图与序列。

## 何时失效

若只用 ACK 就能恢复标签且跨平台性能消失，优先检验平台线索。剔除 ACK 同时改变序列长度，须匹配有效包数。

[[cira-doh]] · [[dataset-shortcuts]]
