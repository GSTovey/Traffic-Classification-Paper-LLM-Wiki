---
type: dataset
entity_id: dataset/gtt23
created: 2026-12-28
status: pending_review
---
# GTT23 的真实出口与转换入口

[[00-dashboard/research-workbench|研究工作台]] · 研究草案，论文结果依原文版本，建议的检验尚未实施。

## 来源、单位与版本

[[03-paper-notes/2026-PAM-A_Measurement_of_Genuine_Tor_Traces_for_Realistic_Website_Fingerprinting|GTT23]] [[00-inbox/PDFs/2026-PAM-A_Measurement_of_Genuine_Tor_Traces_for_Realistic_Website_Fingerprinting.pdf#page=10|p. 10]] 附录 B 和图 6 区分自动访问与真实出口样本。出口实测更贴近自然业务构成，输入位置仍与客户端不同。

## 原文对照与谱系

[[03-paper-notes/2026-NDSS-CELLSHIFT__RTT-Aware_Trace_Transduction_for_Real-World_Website_Fingerprinting|CellShift]] [[00-inbox/PDFs/2026-NDSS-CELLSHIFT__RTT-Aware_Trace_Transduction_for_Real-World_Website_Fingerprinting.pdf#page=10|p. 10]] 表 I 用自有访问配对验证转换。[[03-paper-notes/2026-CCS-Brewing_Under_Pressure__More_Realistic_Tor_Flow_Correlation_Considering_Low_FPRs|ESPRESSO]] p. 9（本地存档） 图 7(a) 的 GTTCorr-All 含转换入口，负例为候选对。原始 GTT23、转换序列和由此组成的候选对共享来源。

## 复用前检查

谱系依次登记出口采集、电路或访问、转换版本、派生样本。训练测试按父活动分开。双侧独立实测子集另列，不能把候选对总数当独立访问数。

[[vantage-pairing]] · [[open-world-budget]]
