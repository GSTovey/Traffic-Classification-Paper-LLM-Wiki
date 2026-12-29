---
type: feature
entity_id: feature/token-coverage
created: 2026-12-28
status: pending_review
---
# 切词与有效字节覆盖

[[00-dashboard/research-workbench|研究工作台]] · 研究草案，论文结果依原文版本，建议的检验尚未实施。

## 信号如何产生

[[03-paper-notes/2025-S&P-TrafficFormer_An_Efficient_Pre-trained_Model_for_Traffic_Data|TrafficFormer]] [[00-inbox/PDFs/2025-S&P-TrafficFormer_An_Efficient_Pre-trained_Model_for_Traffic_Data.pdf#page=4|p. 4]] 把相邻字节组成重叠 bigram。[[03-paper-notes/2025-ESA-MET-LLM__Enhancing_Large_Language_Models_for_Malicious_Encrypted_Traffic_Detection|MET-LLM]] [[00-inbox/PDFs/2025-ESA-MET-LLM__Enhancing_Large_Language_Models_for_Malicious_Encrypted_Traffic_Detection.pdf#page=11|p. 11]] 表 4 同时改变编码和总 token 数。[[03-paper-notes/2025-ICNP-BTRFormer__Hierarchical_Learning_of_Encrypted_Traffic_Using_a_Masked_Autoencoder_with_Block-Based_Traffic_Representation|BTRFormer]] [[00-inbox/PDFs/2025-ICNP-BTRFormer__Hierarchical_Learning_of_Encrypted_Traffic_Using_a_Masked_Autoencoder_with_Block-Based_Traffic_Representation.pdf#page=4|p. 4]] 用 16 字节组织输入。

## 最小对照

分开做固定原始字节、固定 token 上限、固定计算量三组。记录截断前后覆盖的协议字段与有效包数，保留不切词基线。

## 何时失效

若只在 token 上限严格时出现优势，优先解释为信息覆盖或计算分配。跨域收益需要独立采集验证。

[[tokenization-optimal]] · [[matched-ablation]]
