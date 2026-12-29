---
type: reading-review
date: 2026-12-28
---
# 定向补读的论文（公开选录）

## 第一轮　通用方法段复核

原记录含重复的通用方法段。本次依据原文补写研究对象、输入输出、比较条件和适用边界，保留原始等级。下表列出每篇最需要区分的变量。表格或摘要的作者自报值沿用该版本，不做跨论文排名。

## 三个 L3 案例

- **HF-Transformer**。用包头监督学习的结果高，并不能分清字段优势和连接身份记忆。结合 Sweet Danger 先控制字段与切分。
- **PP-OpenNet**。AppScanner 的未知类排序略高，综合开放集指标却更低。评价时同时记录已知识别、拒判和主窗之外的历史访问。
- **GenETC**。表 VII 的去预训练与表 IX 的节点隔离分属两种干预。全图传导时标签不可见，测试边仍可提供结构信息。

## 逐篇对照

| 论文 | 定位 | 需要区分的变量 | 复查入口 |
| --- | --- | --- | --- |
| [[03-paper-notes/2026-INFOCOM-ARI-LLM__Autoregressive_Imputation_for_Network_Traffic_Matrix_via_Large_Language_Models\|ARI-LLM]] | [[00-inbox/PDFs/2026-INFOCOM-ARI-LLM__Autoregressive_Imputation_for_Network_Traffic_Matrix_via_Large_Language_Models.pdf#page=7\|PDF 第 7 页]] | 在相同缺失率下，固定缺失形状后再比较逐轮补全和一次预测。把拓扑规模和观测流比例分开改变。 | [[network-traffic-measurement]] |
| [[03-paper-notes/2026-INFOCOM-Automated_Construction_of_High-Quality_Initial_Seed_Corpus_for_Network_Protocol_Fuzzing\|AutoSeeder]] | [[00-inbox/PDFs/2026-INFOCOM-Automated_Construction_of_High-Quality_Initial_Seed_Corpus_for_Network_Protocol_Fuzzing.pdf#page=1\|PDF 第 1 页]] | 统一初始语料大小和评估时间。覆盖增量必须按协议分组统计，避免样本规模主导平均数。 | [[matched-ablation]] |
| [[03-paper-notes/2026-INFOCOM-HF-Transformer__A_Non-Pretrained_Encrypted_Network_Traffic_Classification_Model_Based_on_Packet_Header_Fields\|HF-Transformer]] | [[00-inbox/PDFs/2026-INFOCOM-HF-Transformer__A_Non-Pretrained_Encrypted_Network_Traffic_Classification_Model_Based_on_Packet_Header_Fields.pdf#page=8\|PDF 第 8 页]] | 固定字段后比较有无预训练，固定训练方式后比较字段组。两组实验各自回答一个问题。 | [[field-visibility]] |
| [[03-paper-notes/2026-INFOCOM-MonPlan__Taming_Network_Measurement_with_Accurate_and_Resource-Efficient_Sketch-INT_Co-Design\|MonPlan]] | [[00-inbox/PDFs/2026-INFOCOM-MonPlan__Taming_Network_Measurement_with_Accurate_and_Resource-Efficient_Sketch-INT_Co-Design.pdf#page=1\|PDF 第 1 页]] | 将选点方案和回传预算分开切换，观察管理任务误差能否在相同带宽下改善。 | [[network-traffic-measurement]] |
| [[03-paper-notes/2026-INFOCOM-PP-OpenNet__Privacy-Preserved_Open_Set_Classification_for_Network_Traffic\|PP-OpenNet]] | [[00-inbox/PDFs/2026-INFOCOM-PP-OpenNet__Privacy-Preserved_Open_Set_Classification_for_Network_Traffic.pdf#page=5\|PDF 第 5 页]] | 同时比较已知分类与未知拒绝。若只优化未知排序，已知类错误仍会造成真实应用误判。 | [[open-world-budget]] |
| [[03-paper-notes/2026-INFOCOM-PacketLoom__A_Unified_Preprocessing_Framework_for_Multi-Modal_Network_Traffic_Analysis\|PacketLoom]] | [[00-inbox/PDFs/2026-INFOCOM-PacketLoom__A_Unified_Preprocessing_Framework_for_Multi-Modal_Network_Traffic_Analysis.pdf#page=5\|PDF 第 5 页]] | 同一分组清单下对齐输入张量。检查缓存命中率和模型随机性是否能解释性能差值。 | [[iscx-vpn]] |
| [[03-paper-notes/2026-INFOCOM-Practical_VPN_Fingerprinting_using_Coarse_Inference_of_Field_Specifications_in_Data_Channels\|VPNSpotter]] | [[00-inbox/PDFs/2026-INFOCOM-Practical_VPN_Fingerprinting_using_Coarse_Inference_of_Field_Specifications_in_Data_Channels.pdf#page=8\|PDF 第 8 页]] | 先按可见外层条件分组，再对照全部输入的拒判率与非 VPN 错报。保留可见信息不足的组。 | [[cohort-retention]] |
| [[03-paper-notes/2026-INFOCOM-Synecdoche__Efficient_and_Accurate_In-Network_Traffic_Classification_via_Direct_Packet_Sequential_Pattern_Matching\|Synecdoche]] | [[00-inbox/PDFs/2026-INFOCOM-Synecdoche__Efficient_and_Accurate_In-Network_Traffic_Classification_via_Direct_Packet_Sequential_Pattern_Matching.pdf#page=8\|PDF 第 8 页]] | 与 NetBeacon 和 Brain-on-Switch 按相同流容量比较，分别读宏观资源占用和每类 F1。 | [[prefix-budget]] |
| [[03-paper-notes/2026-TDSC-A_Unified_Oversampling-Based_Imbalance_Processing_Framework_for_Network_Traffic_Anomaly_Detection\|HeteAUG]] | [[00-inbox/PDFs/2026-TDSC-A_Unified_Oversampling-Based_Imbalance_Processing_Framework_for_Network_Traffic_Anomaly_Detection.pdf#page=11\|PDF 第 11 页]] | 统计层的稀有类补充与可回放样本是独立要求，二者各需质量指标。 | [[cohort-retention]] |
| [[03-paper-notes/2026-TDSC-Behavioral_Evidence-Based_Hierarchical_Decision_Refinement_for_Encrypted_Malicious_Traffic_Classification_in_Decentralized_Data_Circulation\|THEMIS]] | [[00-inbox/PDFs/2026-TDSC-Behavioral_Evidence-Based_Hierarchical_Decision_Refinement_for_Encrypted_Malicious_Traffic_Classification_in_Decentralized_Data_Circulation.pdf#page=9\|PDF 第 9 页]] | 与扁平多分类和强制子类输出分别比较，检查局部细化对错报与未决的影响。 | [[cohort-retention]] |
| [[03-paper-notes/2026-TDSC-Drift-Aware_Adaptive_Website_Fingerprinting\|Aion]] | [[00-inbox/PDFs/2026-TDSC-Drift-Aware_Adaptive_Website_Fingerprinting.pdf#page=10\|PDF 第 10 页]] | 与 Proteus 对照时保持目标标签预算和漂移间隔一致，标注策略本身也要比较。 | [[target-access]] |
| [[03-paper-notes/2026-TDSC-Fooling_Multi-Tab_Browsing__Few-Shot_Website_Fingerprinting_Attacks_and_Lightweight_Obfuscation_Defenses\|FMWF 与 TGTO]] | [[00-inbox/PDFs/2026-TDSC-Fooling_Multi-Tab_Browsing__Few-Shot_Website_Fingerprinting_Attacks_and_Lightweight_Obfuscation_Defenses.pdf#page=1\|PDF 第 1 页]] | 将合成预训练的收益与真实并发微调的收益拆开，防护效果另附开销。 | [[vantage-pairing]] |
| [[03-paper-notes/2026-TDSC-GenETC__Dynamic_Graph-enhanced_Fine-tuning_for_Encrypted_Traffic_Classification\|GenETC]] | [[00-inbox/PDFs/2026-TDSC-GenETC__Dynamic_Graph-enhanced_Fine-tuning_for_Encrypted_Traffic_Classification.pdf#page=14\|PDF 第 14 页]] | 去预训练、同时移除图与预训练、隔离节点分别对应初始化、联合模块和外推边界。 | [[graph-structure]] |
| [[03-paper-notes/2026-TDSC-Is_the_Data_Really_Noisy_Rethinking_Traffic_Filtering_for_Encrypted_Traffic_Classification\|TraCare]] | [[00-inbox/PDFs/2026-TDSC-Is_the_Data_Really_Noisy_Rethinking_Traffic_Filtering_for_Encrypted_Traffic_Classification.pdf#page=4\|PDF 第 4 页]] | 比较仅训练过滤、仅测试过滤、都过滤和都不过滤，逐类检查覆盖与错误。 | [[cohort-retention]] |

[[research-workbench|研究工作台]] · [[reading-priorities|复核清单]]

## 第二轮　通用模板复核

本组保留原阅读等级。部分相邻安全研究只归纳原文评估范围，未推演实现方法。问题均为跨论文复核建议。

| 论文 | 定位 | 需要验证的问题 | 入口 |
| --- | --- | --- | --- |
| [[03-paper-notes/2026-TDSC-RearView__Secure_Two-Stage_Malicious_Traffic_Identification_with_Dynamic_Relationship_Awareness\|RearView]] | [[00-inbox/PDFs/2026-TDSC-RearView__Secure_Two-Stage_Malicious_Traffic_Identification_with_Dynamic_Relationship_Awareness.pdf#page=9\|p. 9]] | 保留全部被粗筛排除的流后，二级图模型的增量有多大？ | [[graph-structure]] |
| [[03-paper-notes/2026-TDSC-TridentDNS__Detecting_Diverse_DNS_Tunnels_Via_Multidimensional_Features\|TridentDNS]] | [[00-inbox/PDFs/2026-TDSC-TridentDNS__Detecting_Diverse_DNS_Tunnels_Via_Multidimensional_Features.pdf#page=1\|p. 1]] | 同一主机产生多个解析会话后，按主机计算的误报还稳定吗？ | [[open-world-budget]] |
| [[03-paper-notes/2026-TIFS-DualGuard__An_Adaptive_Detection_Framework_for_Concurrent_Malicious_and_Normality_Drifts_in_Network_Traffic\|DualGuard]] | [[00-inbox/PDFs/2026-TIFS-DualGuard__An_Adaptive_Detection_Framework_for_Concurrent_Malicious_and_Normality_Drifts_in_Network_Traffic.pdf#page=12\|p. 12]] | 正常环境迁移和新家族同时出现时，门控能否区分两类变化？ | [[decision-or-representation]] |
| [[03-paper-notes/2026-TIFS-Two_Heads_Are_Better_Than_One__Models-to-Model_Learning_for_Encrypted_Traffic_Analysis\|M2ML]] | [[00-inbox/PDFs/2026-TIFS-Two_Heads_Are_Better_Than_One__Models-to-Model_Learning_for_Encrypted_Traffic_Analysis.pdf#page=7\|p. 7]] | 教师犯同一种错时，共识加权还能提高准确率吗？ | [[target-access]] |
| [[03-paper-notes/2026-TIFS-Two_Heads_Are_Not_Better_Than_One__Continual_Learning_From_Multiple_Models_for_Encrypted_Traffic_Analysis\|DBCL]] | [[00-inbox/PDFs/2026-TIFS-Two_Heads_Are_Not_Better_Than_One__Continual_Learning_From_Multiple_Models_for_Encrypted_Traffic_Analysis.pdf#page=1\|p. 1]] | 调整教师到达顺序后，早期任务的保留率是否仍稳定？ | [[target-access]] |
| [[03-paper-notes/2026-TON-Avatar__Securing_Anonymous_Communication_With_Relay_Anonymity\|Avatar]] | [[00-inbox/PDFs/2026-TON-Avatar__Securing_Anonymous_Communication_With_Relay_Anonymity.pdf#page=1\|p. 1]] | 跨网络环境的时延差有多少来自路径变化？ | [[vantage-pairing]] |
| [[03-paper-notes/2026-TON-Fighting_the_Enemy_Within__Traffic_Semantics-Driven_Framework_Against_Noisy_Labels_for_Robust_Traffic_Classification\|FlowRefiner+]] | [[00-inbox/PDFs/2026-TON-Fighting_the_Enemy_Within__Traffic_Semantics-Driven_Framework_Against_Noisy_Labels_for_Robust_Traffic_Classification.pdf#page=9\|p. 9]] | 真实标签错配下，纠错相对简单剔除能多保留多少样本？ | [[cohort-retention]] |
| [[03-paper-notes/2026-TON-KAN-Vis__Efficient_and_Lightweight_Visual_Technique_for_Network_Traffic_Classification_Using_KolmogorovArnold_Network\|KAN-Vis]] | [[00-inbox/PDFs/2026-TON-KAN-Vis__Efficient_and_Lightweight_Visual_Technique_for_Network_Traffic_Classification_Using_KolmogorovArnold_Network.pdf#page=7\|p. 7]] | 固定分箱以后，准确率差距还剩多少？ | [[packet-size-direction]] |
| [[03-paper-notes/2026-TON-SRViT__A_Robust_Online_Encrypted_Traffic_Classification_Based_on_Vision_Transformer\|SRViT]] | [[00-inbox/PDFs/2026-TON-SRViT__A_Robust_Online_Encrypted_Traffic_Classification_Based_on_Vision_Transformer.pdf#page=13\|p. 13]] | 若两组使用相同历史，增量更新还有多少额外收益？ | [[decision-or-representation]] |
| [[03-paper-notes/2026-TON-When_Pre-Training_Meets_Contrast_Learning__Few-Shot_Encrypted_Traffic_Classification_With_Novelty_Detection\|预训练与对比学习的少样本分类]] | [[00-inbox/PDFs/2026-TON-When_Pre-Training_Meets_Contrast_Learning__Few-Shot_Encrypted_Traffic_Classification_With_Novelty_Detection.pdf#page=8\|p. 8]] | 从每类固定百分比改成固定条数后，各类表现怎样变化？ | [[open-world-budget]] |

## 补查　自监督与少样本

[[03-paper-notes/2026-TON-Encrypted_Network_Traffic_Classification_Using_Generative_and_Contrastive_Self-Supervised_Learning|生成与对比自监督]] 的 [[00-inbox/PDFs/2026-TON-Encrypted_Network_Traffic_Classification_Using_Generative_and_Contrastive_Self-Supervised_Learning.pdf#page=7|p. 7]] 用同父流的子序列构造训练信号。下游冻结编码器。比较其他少样本方法时，先查百分比和绝对样本数是否匹配。
