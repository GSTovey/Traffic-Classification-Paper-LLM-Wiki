---
type: claims
name: contradictions
created: "2026-05-27"
updated: "2026-12-28"
---

# Contradictions

> [!warning] 2026-12-28 引用暂停
> CLM-0003 与 EV-V2-SWEET-SPLIT 的旧签审误读表 5。历史状态仅供追溯。[[09-claims/evidence-review-20261228#四格复核|核对表 4–6]]，另见 [[09-claims/review-history-20261228|修订依据]]。CLM-0801 已正式签审。

本页面用于记录不同论文之间的结论冲突、适用条件差异和实验设置差异。

## 当前关系

2026-11-19 依据维护者授权，由 Codex 对照原文处置 26 项历史关系。`unresolved` 保留证据缺口。历史编号见 [[claim-migration-map]]。

| 关系 ID | relation_type | 关联命题 | 签审记录 |
| --- | --- | --- | --- |
| LEG-R-001 | method_difference | CLM-0001、CLM-0801、CLM-0006、CLM-0007 | [[03-paper-notes/2022-WWW-ET-BERT__A_Contextualized_Datagram_Representation_with_Pre-training_Transformers_for_Encrypted_Traffic_Classification\|ET-BERT]] §3.2、Tables 3–4 使用原文的字节流表示。[[03-paper-notes/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification\|Sweet Danger]] Tables 4–5 固定训练状态比较划分，Table 6 另测字段干预。[[03-paper-notes/2025-S&P-SoK_Decoding_the_Enigma_of_Encrypted_Network_Traffic_Classifiers\|SoK]] §5.3.8 与 [[03-paper-notes/2026-IMC-Replicability__Challenging_the_Myth_of_Randomness_Patterns_in_Encrypted_Traffic\|IMC 复核]] §5–6 分别控制输入和统计混杂。旧命题缺平行的输入隔离。 |
| LEG-R-002 | method_difference | CLM-0801、CLM-0101、CLM-0103 | [[03-paper-notes/2025-S&P-SoK_Decoding_the_Enigma_of_Encrypted_Network_Traffic_Classifiers\|SoK]] §5.1–5.3 比较数据组成和输入遮蔽。[[03-paper-notes/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification\|Sweet Danger]] Tables 7–8 在 TLS-120 内比较手工与冻结表示，分列去 IP 结果。排序以各自数据、划分及输入为限。 |
| LEG-R-003 | temporal_evolution | CLM-0301、CLM-0302、CLM-0304 | [[03-paper-notes/2018-CCS-Deep_Fingerprinting_Undermining_Website_Fingerprinting_Defenses_with_Deep_Learning\|DF]] Table 3 与 [[03-paper-notes/2024-S&P-Real-Time_Website_Fingerprinting_Defense_via_Traffic_Cluster_Anonymization\|Palette]] Table 3 对应不同代际防御和闭集语料。Palette 的 DF 行同列带宽与时间开销。 |
| LEG-R-004 | method_difference | CLM-0801 | 按训练状态分别比较两种划分，见 [[evidence-review-20261228#四格复核]]。 |
| LEG-R-005 | scope_difference | CLM-0101、CLM-0103、CLM-0401 | [[03-paper-notes/2025-CCS-MM4flow__A_Pre-trained_Multi-modal_Model_for_Versatile_Network_Traffic_Analysis\|MM4flow]] Table 3 的多视图下游对照与 [[03-paper-notes/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification\|Sweet Danger]] Tables 3、8 的包分类比较缺统一输入集合与训练预算，分别解释。 |
| LEG-R-006 | method_difference | CLM-0103 | [[03-paper-notes/2022-WWW-ET-BERT__A_Contextualized_Datagram_Representation_with_Pre-training_Transformers_for_Encrypted_Traffic_Classification\|ET-BERT]] §4.1 明确使用 Macro Average。[[03-paper-notes/2024-ICNP-NetMamba__Efficient_Network_Traffic_Classification_via_Pre-training_Unidirectional_Mamba\|NetMamba]] §IV-A 标为 weighted F1。[[03-paper-notes/2023-AAAI-Yet_Another_Traffic_Classifier_a_Masked_Autoencoder_Based_Traffic_Transformer_With_Multi-level_Flow_Representation\|YaTC]] Metrics 给出 F1 公式。[[03-paper-notes/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification\|Sweet Danger]] §4 批评若干既有报告的聚合方式。旧表关于 ET-BERT 使用 micro 的说法由原文纠正。 |
| LEG-R-007 | scope_difference | CLM-0001、CLM-0801、CLM-0007 | [[03-paper-notes/2025-S&P-SoK_Decoding_the_Enigma_of_Encrypted_Network_Traffic_Classifiers\|SoK]] §5.3.8 用 E1 隔离载荷、E2/E3 保留长度变换。[[03-paper-notes/2022-WWW-ET-BERT__A_Contextualized_Datagram_Representation_with_Pre-training_Transformers_for_Encrypted_Traffic_Classification\|ET-BERT]] §3.2 与 Table 4 是原系统的编码和预训练对照，输入归因边界不同。 |
| LEG-R-008 | method_difference | CLM-0302、CLM-0304 | [[03-paper-notes/2024-S&P-Real-Time_Website_Fingerprinting_Defense_via_Traffic_Cluster_Anonymization\|Palette]] §6.1–6.2 的闭集评估和 [[03-paper-notes/2025-CCS-Swallow__A_Transfer-Robust_Website_Fingerprinting_Attack_via_Consistent_Feature_Learning\|Swallow]] §2、§6 及附录的跨条件评估均包含 Palette。对应语料、目标域适配资料与训练设置分别保留。 |
| LEG-R-009 | scope_difference | CLM-0201、CLM-0202、CLM-0204 | [[03-paper-notes/2025-TIFS-Bottom_Aggregating_Top_Separating_An_Aggregator_and_Separator_Network_for_Encrypted_Traffic_Understanding\|ASNet]] §III-A 沿用语言 BERT 的已有预训练表征，省去额外流量预训练。[[03-paper-notes/2022-WWW-ET-BERT__A_Contextualized_Datagram_Representation_with_Pre-training_Transformers_for_Encrypted_Traffic_Classification\|ET-BERT]] Table 4 记录模型内消融。不同初始化与输入使结论适用范围不同。 |
| LEG-R-010 | method_difference | CLM-0103、CLM-0204、CLM-0403 | [[03-paper-notes/2026-arXiv-TrafficMoE__Heterogeneity-aware_Mixture_of_Experts_for_Encrypted_Traffic_Classification\|TrafficMoE]] 的架构和消融、[[03-paper-notes/2026-arXiv-NetMamba+__A_Framework_of_Pre-trained_Models_for_Efficient_and_Accurate_Network_Traffic_Classification\|NetMamba+]] Tables V、VII 分别检验各自方案。架构排序缺同输入、参数预算与训练协议的正面对照。 |
| LEG-R-011 | scope_difference | CLM-0304 | [[03-paper-notes/2025-INFOCOM-STAR__Semantic-Traffic_Alignment_and_Retrieval_for_Zero-Shot_HTTPS_Website_Fingerprinting\|STAR]] §V、Fig. 4 对未见 HTTPS 网站做跨模态检索。[[03-paper-notes/2018-CCS-Deep_Fingerprinting_Undermining_Website_Fingerprinting_Defenses_with_Deep_Learning\|DF]] §5–6 使用监督式 Tor 网站识别。已知网站描述及目标流量标签权限不同。 |
| LEG-R-012 | method_difference | CLM-0801、CLM-0007、CLM-0103 | [[03-paper-notes/2026-arXiv-Bias_in_the_Shadows__Explore_Shortcuts_in_Encrypted_Network_Traffic_Classification\|Bias in the Shadows]] §4 干预标识和时间字段，[[03-paper-notes/2022-WWW-ET-BERT__A_Contextualized_Datagram_Representation_with_Pre-training_Transformers_for_Encrypted_Traffic_Classification\|ET-BERT]] Tables 2–3 使用原评估协议，[[03-paper-notes/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification\|Sweet Danger]] Tables 4–5 改变分组划分。共有语料和各类控制分别追踪。 |
| LEG-R-013 | scope_difference | CLM-0201、CLM-0203、CLM-0204 | [[03-paper-notes/2026-arXiv-TrafficMoE__Heterogeneity-aware_Mixture_of_Experts_for_Encrypted_Traffic_Classification\|TrafficMoE]] 的去预训练结果属于其自身设置，[[03-paper-notes/2025-TIFS-Bottom_Aggregating_Top_Separating_An_Aggregator_and_Separator_Network_for_Encrypted_Traffic_Understanding\|ASNet]] §III-A 依赖语言预训练表征。跨架构必要性仍需共同对照。 |
| LEG-R-014 | scope_difference | CLM-0401、CLM-0402、CLM-0403 | [[03-paper-notes/2025-CCS-MM4flow__A_Pre-trained_Multi-modal_Model_for_Versatile_Network_Traffic_Analysis\|MM4flow]] Table 3 报告单视图与多视图。[[03-paper-notes/2026-arXiv-Multimodal_Reasoning_with_LLM_for_Encrypted_Traffic_Interpretation__A_Benchmark\|mmTraffic]] 对齐讨论中 USTC-TFC-2016 的 0.9887 与 0.8624 来自 NetMamba 与 mmTraffic 的系统对照。分类与多任务对齐条件分别保留。 |
| LEG-R-015 | unresolved | CLM-0602、CLM-0401、CLM-0403 | [[03-paper-notes/2022-COMST-Machine_Learning-Powered_Encrypted_Network_Traffic_Analysis_A_Comprehensive_Survey\|COMST 综述]] 描述常见特征。[[03-paper-notes/2026-JCN-TARL__Multi-task_adaptive_representation_learning_for_secure_encrypted_traffic_analysis\|TARL]] 的 PCA、[[03-paper-notes/2026-TNSM-HyTMTC__A_Pre-Training_Method_for_Multi-Scenario_Network_Traffic_Classification_With_Hybrid_Transformer-Mamba\|HyTMTC]] Table VIII 与 [[03-paper-notes/2026-arXiv-The_Colossus_with_Feet_of_Clay__Debunking_Encrypted_Traffic_Classifiers_under_PQC_Evolution\|Colossus]] N-N 特征消融对应不同任务及干预，普适排序缺共同实验。 |
| LEG-R-016 | scope_difference | CLM-0303、CLM-0304 | [[03-paper-notes/2026-arXiv-Reality_Check_for_Tor_Website_Fingerprinting_in_the_Open_World\|Reality Check]] Table 3 的 π₁₀ 与召回对应指定观测、监控集和基率。[[03-paper-notes/2026-arXiv-Conformal_Prediction_for_Offensive_Security\|Conformal Prediction]] §4.1 引述较早的外部有效性问题，[[03-paper-notes/2022-USENIX-Online_Website_Fingerprinting__Evaluating_Website_Fingerprinting_Attacks_on_Tor_in_the_Real_World\|Online WF]] Fig. 9 比较不同监控集合。两侧缺可比的单一评估口径。 |
| LEG-R-017 | method_difference | CLM-0302、CLM-0304 | [[03-paper-notes/2025-WSDM-DTPN__A_Diffusion-based_Traffic_Purification_Network_for_Tor_Website_Fingerprinting\|DTPN]] Tables 2、4 报告自身设置下的准确率，[[03-paper-notes/2026-arXiv-Chameleon__Robust_Defense_Against_Tor_Website_Fingerprinting_via_Many-to-Many_Traffic_Morphing\|Chameleon]] 另在不同防御及样本条件报告 F1。恢复方法、指标和语料分别记录。 |
| LEG-R-018 | method_difference | CLM-0102、CLM-0601 | [[03-paper-notes/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions\|NestTor]] Figs. 5–6 分列共用代理门控、端到端与匹配输入和树预算的结构消融。macro-F1 按 ToP、Non-ToP 两类计算。 |
| LEG-R-019 | scope_difference | CLM-0201、CLM-0202、CLM-0203、CLM-0204 | [[03-paper-notes/2026-INFOCOM-HF-Transformer__A_Non-Pretrained_Encrypted_Network_Traffic_Classification_Model_Based_on_Packet_Header_Fields\|HF-Transformer]] Tables III–IV 是包头字段监督路线，[[03-paper-notes/2026-TDSC-GenETC__Dynamic_Graph-enhanced_Fine-tuning_for_Encrypted_Traffic_Classification\|GenETC]] Table VII 是保留动态图的初始化消融，[[03-paper-notes/2026-TON-When_Pre-Training_Meets_Contrast_Learning__Few-Shot_Encrypted_Traffic_Classification_With_Novelty_Detection\|少样本预训练研究]] 分别比较少样本与新类检测。范围各异。 |
| LEG-R-020 | method_difference | CLM-0801、CLM-0103 | [[03-paper-notes/2026-TDSC-Is_the_Data_Really_Noisy_Rethinking_Traffic_Filtering_for_Encrypted_Traffic_Classification\|TraCare]] 研究流量筛选导致的观测样本变化。[[03-paper-notes/2026-TON-Fighting_the_Enemy_Within__Traffic_Semantics-Driven_Framework_Against_Noisy_Labels_for_Robust_Traffic_Classification\|FlowRefiner+]] 研究训练标签噪声。干预对象与评估口径不同。 |
| LEG-R-021 | scope_difference | CLM-0304 | [[03-paper-notes/2026-TDSC-Drift-Aware_Adaptive_Website_Fingerprinting\|Aion]] Tables II–III 定义 14–270 天时间漂移，[[03-paper-notes/2026-TDSC-Fooling_Multi-Tab_Browsing__Few-Shot_Website_Fingerprinting_Attacks_and_Lightweight_Obfuscation_Defenses\|FMWF]] Tables II–III 研究少量多标签页真实样本。站点、时间及目标标签权限未匹配。 |
| LEG-R-022 | scope_difference | CLM-0104、CLM-0103 | [[03-paper-notes/2025-NIPS-Self-Supervised_Learning_of_Graph_Representations_for_Network_Intrusion_Detection\|GraphIDS]] Table 3 的 CSE-CIC-IDS2018 v3 PR-AUC 均值为 0.8819 对 0.2555，v2 为 0.9201 对 0.9287。版本共享底层语料，特征与聚合不同。 |
| LEG-R-023 | scope_difference | CLM-0607、CLM-0609 | [[03-paper-notes/2026-TIFS-HAD__Hierarchical_Adversarial_Defense_for_Network_Intrusion_Detection\|HAD]] Tables XI–XII 测 AnoShift 时间漂移和良性适配。[[03-paper-notes/2026-COSINT-北邮时金桥\|COSINT 报告]] 第 27 页 Table IV 报告低基率单流多类别识别。任务标签、校准与误报分母各自保留。 |
| LEG-R-024 | scope_difference | CLM-0005、CLM-0103、CLM-0403 | [[03-paper-notes/2026-TDSC-CryptoFormer__Multi-Currency_Traffic_Classification_Via_Two-Stage_Transformer_Architecture\|CryptoFormer]] Table V 给定基准下的系统比较，Fig. 8 单列 18 种资产明密文混合消融。缺等字段等预算的预训练范式反事实。 |
| LEG-R-025 | scope_difference | — | [[03-paper-notes/2026-TDSC-Trustworthy_Traffic_Analysis_via_Large_Language_Models\|MPA-LLM]] §I、§IV-B Table V 明确承接 [[03-paper-notes/2026-INFOCOM-ARI-LLM__Autoregressive_Imputation_for_Network_Traffic_Matrix_via_Large_Language_Models\|ARI-LLM]]。GÉANT 的插补 NRMSE 与 WS-DREAM 的多列误差排序会变，按同谱系和指标登记。 |
| LEG-R-026 | unresolved | — | [[03-paper-notes/2026-S&P-CenRL__A_Framework_for_Performing_Intelligent_Censorship_Measurements\|CenRL]] 摘要与 §6.2 对实测汇总给出约 2.5× 与约 2.75×，可见文本缺共同的汇总分母和聚合步骤。引用两个表述时保留各自出处。 |

## 待核验关系

本批旧关系已逐项处置。仍缺同口径证据或汇总资料的事项在上表标为 `unresolved`。

## 签审前候选关系

以下保留候选表原文。

表中关系用于本轮复核，实际可比性和方向由人工审核。用途与状态见 [[proposition-index]]。

| 旧记录 | relation_type | 关联命题 | 可比性依据 |
| --- | --- | --- | --- |
| LEG-R-001 | method_difference | CLM-0001、CLM-0003、CLM-0006、CLM-0007 | 输入分离与统计假设有差异，尚缺同设置正反结果。 |
| LEG-R-002 | method_difference | CLM-0003、CLM-0101、CLM-0103 | 表示、训练协议、数据构成与输入共同改变。 |
| LEG-R-003 | temporal_evolution | CLM-0301、CLM-0302、CLM-0304 | 不同代际防御和数据，各自闭集结果可追原表。 |
| LEG-R-004 | method_difference | CLM-0003 | 同一复核中用匹配冻结条件比较两种划分。 |
| LEG-R-005 | scope_difference | CLM-0101、CLM-0103、CLM-0401 | 任务、视图与预算不同。 |
| LEG-R-006 | method_difference | CLM-0103 | 宏微聚合评估口径不同；需要相同预测和分母。 |
| LEG-R-007 | scope_difference | CLM-0001、CLM-0003、CLM-0007 | 纯密文对照与含可见字段的字节输入分开。 |
| LEG-R-008 | method_difference | CLM-0302、CLM-0304 | 是否重训、数据和评估条件待匹配。 |
| LEG-R-009 | scope_difference | CLM-0201、CLM-0202、CLM-0204 | 模型、输入和任务不同，旧“必要性”拆为受控命题。 |
| LEG-R-010 | method_difference | CLM-0103、CLM-0204、CLM-0403 | 骨干与输入、预训练、训练预算混杂。 |
| LEG-R-011 | scope_difference | CLM-0304 | 目标标签权限与监控集合分别建条件。 |
| LEG-R-012 | method_difference | CLM-0003、CLM-0007、CLM-0103 | 不同的输入遮蔽、漏划与数据组成应各自核对。 |
| LEG-R-013 | scope_difference | CLM-0201、CLM-0203、CLM-0204 | 具体预训练消融和必要性是不同尺度的判断。 |
| LEG-R-014 | scope_difference | CLM-0401、CLM-0402、CLM-0403 | 视图、融合代价和任务不同。 |
| LEG-R-015 | unresolved | CLM-0602、CLM-0401、CLM-0403 | 缺三种侧信道同输入、同任务的受控排序。 |
| LEG-R-016 | scope_difference | CLM-0303、CLM-0304 | 不同站点选择、监控负类、数据来源和指标。 |
| LEG-R-017 | method_difference | CLM-0302、CLM-0304 | 各防御与观测条件不同，适用性待受控验证。 |
| LEG-R-018 | method_difference | CLM-0102、CLM-0601 | 相同门控和端到端协议分开；匹配 RF 是独立对照问题。 |
| LEG-R-019 | scope_difference | CLM-0201、CLM-0202、CLM-0203、CLM-0204 | HF 与 GenETC 各自可读原表，不能直接对照初始化。 |
| LEG-R-020 | method_difference | CLM-0003、CLM-0103 | 噪声定义、过滤、标签和数据划分不同。 |
| LEG-R-021 | scope_difference | CLM-0304 | 漂移与多标签页防御需相同站点、采集域和标签权限。 |
| LEG-R-022 | scope_difference | CLM-0104、CLM-0103 | CIC v2/v3 底层语料共享，特征与聚合变化。 |
| LEG-R-023 | scope_difference | CLM-0607、CLM-0609 | 负类参照、标签与漂移设置不同。 |
| LEG-R-024 | scope_difference | CLM-0005、CLM-0103、CLM-0403 | 窄任务明密文混合对照与通用表示不同。 |

## 历史关系记录

> 旧裁决保留在历史原表。可比证据、不同条件及时间演化按现行关系记录追踪。

<!-- evidence-governance:archive:start -->
## 矛盾记录

| 问题 | 论文 A | 论文 B | 冲突点 | 可能原因 | current_verdict | verdict_basis | verdict_confidence |
|---|---|---|---|---|---|---|---|
| 加密 payload 是否可学习 | ET-BERT (WWW 2022)：声称从加密 datagram 中通过 MBM 预训练学到有意义的上下文表示，CSTNET-TLS 1.3 F1 达 97.4% | Sweet Danger (SIGCOMM 2025)：证明加密 payload 上做 MAE 预训练在理论上不可行，ET-BERT 在 per-flow split + frozen encoder 下 TLS-120 F1 仅 6.7% | ET-BERT 声称加密 payload 中存在可学习模式，Sweet Danger 证明这些"模式"主要来自 per-packet split 导致的数据泄漏和 shortcut learning（如 TCP SeqNo/AckNo） | ET-BERT 使用 per-packet split 使同一流的数据包同时出现在训练集和测试集，模型通过 implicit flow ID 将测试包关联到训练集标签；Sweet Danger 揭示移除 SeqNo/AckNo/Timestamp 后 ET-BERT 准确率从 97.4% 暴跌至 19.5% | B_wins | SoK+Sweet Danger+Bias三方独立验证，使用更严格评估协议(per-flow split, SII遮蔽)得出一致结论；本批（2026-09-19）新增挑战：BTRFormer(ICNP 2025)以 AES 16 字节块结构可学性主张密文非完美随机、Few-Packet(IWQoS 2026)断言 payload 含判别性局部结构——前者未做受控 split 评估、后者无消融属设计断言，均不足以推翻；另有 4 篇新论文（Dynamic Malicious/AdaDoHTool/Odysseus/HALO）继续支持本行结论（绕过 payload 检查或仅用长度/元数据即达 SOTA） | high |
| 深度学习 vs 传统 ML 在加密流量分类中的优劣 | SoK (S&P 2025)：通过 348 次特征遮蔽实验证明，ET-BERT 和 YaTC 等深度学习分类器的高性能源于 SII 过拟合和过时数据集，仅用加密 payload 时准确率仅 0.12 | ET-BERT (WWW 2022)、YaTC、NetMamba 等多篇深度学习论文：声称深度学习方法在加密流量分类上显著优于传统 ML，F1 达 95%+ | SoK 认为深度学习分类器的高准确率是"虚假繁荣"，真正从加密流量中学到的信息极为有限；DL 论文则声称自动特征学习优于手工特征 | SoK 发现 ISCXVPN2016 含 98.9% 未加密流量、USTC-TFC2016 含 94.7% 未加密流量，DL 模型实际在学习未加密内容特征而非加密模式；SII（IP/端口/MAC）匿名化后性能骤降 | B_wins | SoK 348次遮蔽实验+Sweet Danger per-flow split下RF均优于DL，证据链完整 | high |
| WF 攻击是否已攻破现有防御 | Deep Fingerprinting (CCS 2018)：声称 DF 在 WTF-PAD 上达 90.7% 准确率，首次攻破轻量级防御 | Palette (S&P 2024)：声称通过流量聚类匿名化将 SOTA WF 攻击准确率平均降低 73.60%，DF 在 Palette 防御下准确率仅 20.27% | DF 认为深度学习可攻破 WTF-PAD 等轻量防御；Palette 认为通过 traffic cluster anonymization 可有效抵御包括 DF 在内的所有 SOTA 攻击 | 评估的防御代际不同：WTF-PAD 是 2016 年的 obfuscation 类防御，仅做随机填充；Palette 是 2024 年的 regularization 类防御，将相似网站统一为相同流量模式。攻防军备竞赛持续升级 | context_dependent | 攻防代际不同，WTF-PAD(2016)已被攻破但Palette(2024)有效防御DF，攻防军备持续升级 | medium |
| 数据集划分方式对结论的影响 | ET-BERT (WWW 2022) 及多数 DL 论文：使用 per-packet split（8:1:1），报告 95%+ 准确率 | Sweet Danger (SIGCOMM 2025)：主张必须使用 per-flow split，同一 TCP 流的包不能同时出现在训练集和测试集 | 同一模型在不同划分方式下性能差距巨大：ET-BERT 在 per-packet split 下 TLS-120 F1=96.8%，per-flow split 下 F1=21.5%（unfrozen）/ 6.7%（frozen） | per-packet split 将同一流的包随机分散到训练集和测试集，模型利用 TCP 协议中的隐式流标识符（SeqNo、AckNo、TCP timestamp 共约 64-bit）将测试包关联到训练集中的类标签，构成严重的数据泄漏 | B_wins | per-flow split是更严格的协议，per-packet split存在64-bit隐式流标识符导致的数据泄漏；本批口径张力（2026-09-19）：UTFormer(TIFS 2026)按流切分（掩码 IP/端口）仍报 99.99%（从零训练、包级任务），Odysseus(IWQoS 2026)无泄漏协议下 ET-BERT/YaTC 达 56.98–74.35（微调口径）——暴跌幅度依赖 frozen vs fine-tune 口径与任务类型，泄漏方向性结论不受影响；HALO 新证据继续支持泄漏一侧 | high |
| 表征学习 vs 浅层模型的实际价值 | MM4flow (CCS 2025)：通过 TB 级多模态预训练在六项任务上均优于 baseline，加密隧道网站识别准确率提升 84% | Sweet Danger (SIGCOMM 2025)：在 per-flow split + frozen encoder 设置下，所有表征学习模型（ET-BERT、YaTC、NetMamba）均不如 Random Forest + 手工特征（LightGBM TLS-120 F1=82.4% vs Pcap-Encoder 63.7%） | MM4flow 声称预训练表征学习是加密流量分析的未来方向；Sweet Danger 认为当前表征学习模型的实际价值有限，浅层模型 + 专家特征仍占优 | 评估设置和任务类型不同：MM4flow 使用 TB 级真实流量预训练并采用 packet length + payload 双模态，在特定任务（加密隧道识别）上 packet length 模态贡献巨大；Sweet Danger 仅评估单模态（payload）且使用严格的 frozen encoder 评估，揭示了 payload-only 表征的质量缺陷 | undecided | MM4flow用TB级多模态预训练在特定任务上有优势，Sweet Danger用严格单模态评估显示浅层更好，条件不同无法直接比较；本批双向证据（2026-09-19）：2 篇支持（Ultra-fast：CESNET-TLS22 上 CNN-CBR 0.923 vs RF 0.925；TDDM-Melatt：frozen 设置下 ET-BERT 0.067/YaTC 0.096 远低于包头特征+XGBoost 头 0.681）；6 篇条件性挑战（BPF-DAG 无预训练超浅层、CipherSight 记录级表示抗时移、HTTP/2 重防御下深度 CNN 最强；BTRFormer/TIPSO-GAN/GCLC 为非受控或跨域对照）——方向仍偏受控设置一侧，挑战多来自不同任务/模态/协议 | medium |
| 评估指标的选择与结论可靠性 | Sweet Danger (SIGCOMM 2025)：批评 micro F1-Score 偏向多数类，推荐使用 macro F1-Score；指出在 macro F1 下已有模型性能被严重高估 | 多数加密流量分类论文（ET-BERT、YaTC、NetMamba 等）：使用 micro F1 或整体准确率报告结果，少数类性能被掩盖 | Sweet Danger 认为使用 micro F1 是误导性的，掩盖了模型在少数类上的糟糕表现；其他论文认为 micro F1 反映了整体分类效果 | 类别不平衡数据集中，micro F1 按样本数加权，少数类的贡献被稀释。例如 ET-BERT 在 120 类 TLS 分类中，热门网站的良好表现可掩盖冷门网站的低准确率。Sweet Danger 的实验显示 micro F1 与 macro F1 差异可达 30%+ | B_wins | Sweet Danger实验显示micro F1与macro F1差距可达30%+，macro F1更能反映少数类性能 | high |
| 流量表示中信息来源的本质 | SoK (S&P 2025)：通过遮蔽实验证明仅头部信息时 ET-BERT 准确率 0.63（与基线一致），仅加密 payload 时仅 0.12，说明头部信息是主要分类依据 | ET-BERT (WWW 2022)：提出 Datagram2Token 框架，声称从加密 datagram 的字节级模式中通过 MBM 学习到上下文关系，是分类性能的关键来源（去除 MBM 后 F1 下降 9.33%） | SoK 认为加密 payload 本身几乎不包含可学习信息，分类主要依赖协议头；ET-BERT 认为 payload 中的字节模式是可学习的且对分类至关重要 | SoK 使用 CipherSpectrum（纯 TLS 1.3 数据集，强加密），ET-BERT 的预训练数据包含弱加密流量（RC4、3DES）和未加密流量。在弱加密/未加密场景下 payload 确实包含可学习模式，但在强加密（TLS 1.3 + AES-GCM）下这些模式消失。两者结论在各自条件下均成立，但泛化性不同 | context_dependent | SoK使用CipherSpectrum(纯TLS 1.3)证明payload不可学习，ET-BERT在弱加密数据上有效，两者结论在各自条件下均成立 | medium |
| WF 防御的鲁棒性与可迁移攻击 | Palette (S&P 2024)：声称在 adversarial training 设置下仍有效，将 RF 攻击准确率降至 36.43%，是唯一同时抵抗 AdvTrain、适应实时流量、掩盖 informative features 的防御 | Swallow (CCS 2025)：通过 CIF 动态对齐和自监督学习，在 Front 防御下准确率 62.41%（比 NetCLR 高 44%），在 RegulaTor 下 33.60%，证明自适应攻击仍可部分攻破防御 | Palette 声称现有防御的不足可通过 traffic cluster anonymization 解决；Swallow 证明即使先进的防御也可通过更好的特征表示和迁移学习部分攻破 | 攻击和防御评估的假设不同：Palette 评估的是传统 WF 攻击（DF、RF 等）在 adversarial training 下的表现；Swallow 提出了全新的攻击范式（CIF + BYOL 自监督 + few-shot 迁移），通过动态时间间隔对齐捕获跨网络条件的一致性特征。两者说明攻防是持续演进的，不存在"终极"防御 | undecided | Palette防御传统攻击有效，Swallow通过新攻击范式(CIF+自监督)部分攻破，说明攻防持续演进无终极方案 | medium |
| 预训练是否必要 | ASNet (TIFS 2025)：不使用任何预训练，在 5 个数据集 / 7 个任务上达到 SOTA，通过 WSA+CSS 模块直接利用 BERT 已有的通用语言知识进行领域适配 | ET-BERT (WWW 2022)、YaTC (AAAI 2023)、MM4flow (CCS 2025)、TrafficGPT (arXiv 2024)：ET-BERT 去除预训练后 F1 从 93.95% 降至 56.38%（-37.57%），MM4flow 和 TrafficGPT 均证明大规模预训练带来显著性能增益 | ASNet 证明无需预训练即可通过领域适配模块（WSA 词义聚合 + CSS 语义分离）达到 SOTA；预训练阵营认为从头构建领域知识是性能的关键来源 | ASNet 通过词义聚合复用 BERT 已有的通用语言知识（本质是 transfer learning），而预训练方法从零构建流量领域专用知识。两种路径可能在不同条件下均有效：ASNet 的方法适合计算资源有限、标注数据充足的场景；预训练方法适合有大规模原始流量数据、追求极致性能的场景。核心差异在于知识来源：通用语言模型的已有知识 vs 流量领域从头学习的知识 | context_dependent | ASNet本质是transfer learning(复用BERT通用知识)，非完全从零学习；复杂架构(MoE等)更依赖预训练，轻量适配方法可能无需额外预训练；本批 10 篇新证据（2026-09-19）：7 篇支持预训练增益（HyTMTC 去预训练 few-shot 83.29%→34.96%、Odysseus -8.65、TARL -3~5、LotBoNC、MambaTIG、Tracegram、BTRFormer 部分数据集）、3 篇弱化必要性（BPF-DAG 无预训练 13M 参数超 ET-BERT、DQSA 无预训练超 ET-BERT/YaTC、GCLC 无预训练超 YaTC），挑战均非受控或口径不一——维持条件依赖结论 | medium |
| MoE vs SSM vs Transformer 架构选择之争 | TrafficMoE (2026)：异质 MoE（头部+载荷分开路由）优于同质 MoE，预训练后 F1 达最优，去除预训练 F1 下降 24.4% | NetMamba+ (2026)：SSM 架构比 Transformer 参数量减少 72 倍但性能接近，多模态融合进一步提升 +8.69% F1 | 两种架构范式均声称高效且高性能：MoE 通过稀疏激活和异质路由实现专业化，SSM 通过线性复杂度和选择性状态实现高效序列建模。两者均强调多模态（头部+载荷）融合的重要性 | MoE 的优势在于可解释的路由机制（头部/载荷分开处理）和预训练后的专业化能力；SSM 的优势在于极低参数量和 O(n) 复杂度，更适合资源受限场景。两者可能在不同部署条件下各有所长：MoE 适合有充足计算资源追求极致性能的场景，SSM 适合边缘部署和实时推理场景 | undecided | 两者在不同部署条件下各有所长：MoE适合充足资源追求极致性能，SSM适合边缘部署实时推理 | low |
| 零样本 vs 少样本 vs 全量训练在 WF 中的可行性 | STAR (2025)：零样本 WF 通过跨模态对齐（CMA）可匹配其他方法 8-shot 水平，三个对齐锚点揭示协议结构泄漏 | 传统 WF 方法（DeepFingerprinting 2018、RobustWF 2024 等）：依赖大量标注流量样本进行全量训练，通常需要每网站数百个 trace | STAR 证明无需任何目标域标注数据即可实现有效 WF 攻击，挑战了 WF 攻击必须依赖大量标注数据的传统假设 | STAR 利用预训练 VLM 的跨模态知识和协议结构的固有泄漏（IP 分组、请求-响应、TLS 特征），将 WF 转化为跨模态对齐问题；传统方法依赖统计特征学习。两者说明 WF 攻击范式正在从特征工程向知识迁移转变，但零样本方法的性能上限仍需进一步验证（STAR 报告的准确率仍低于全量训练 SOTA） | undecided | 零样本WF可匹配8-shot但低于全量训练SOTA，攻击范式正在从特征工程向知识迁移转变 | medium |
| 捷径学习风险与 DL 分类器高准确率的可信度 | Bias in the Shadows (2026)：DL 分类器大量依赖捷径特征（IP/Timestamp/端口），遮蔽捷径特征后准确率反常上升（USTC-TFC2016, Ransomware），仅头部信息足以实现高准确率分类 | ET-BERT (WWW 2022)、YaTC (AAAI 2023)、NetMamba (2024) 等 DL 论文：声称通过端到端学习从原始流量字节中提取有意义特征，F1 达 95%+ | Bias in the Shadows 与 SoK (2025)、Sweet Danger (2025) 形成"评估批判三角"，共同质疑 DL 分类器的高准确率；DL 论文则坚持端到端学习的有效性 | 捷径特征（IP/Timestamp/端口）在标准数据集中高度与类别标签相关，DL 分类器优先学习这些易得特征而非真正的流量模式。遮蔽后准确率反常上升说明模型存在"负学习"——学到的捷径特征在无捷径时反而干扰分类。这与 SoK 的 SII 过拟合发现和 Sweet Danger 的数据泄漏发现相互印证 | B_wins | Bias+SoK+Sweet Danger形成评估批判三角，三方独立验证DL分类器依赖捷径特征的结论 | high |
| 预训练必要性的进一步证据 | TrafficMoE (2026)：去除预训练后 F1 下降 24.4%，证明预训练对 MoE 架构同样不可或缺 | ASNet (TIFS 2025)：不使用任何预训练，在 5 个数据集 / 7 个任务上达到 SOTA，通过 WSA+CSS 模块直接利用 BERT 已有的通用语言知识 | TrafficMoE 进一步强化了预训练重要性的证据（-24.4%），与 ET-BERT 的 -37.57% 形成一致趋势；ASNet 则证明存在无需预训练的替代路径 | TrafficMoE 的 MoE 架构在去除预训练后路由机制失效（无法区分头部/载荷的专业化需求），说明预训练不仅提供特征表示，还提供架构功能所需的基础知识。ASNet 的替代路径本质是 transfer learning（复用 BERT 通用知识），而非完全从零学习。两者可能在不同架构和任务下各有所长：MoE 等复杂架构更依赖预训练，而利用已有预训练模型的轻量适配方法可能无需额外预训练 | context_dependent | TrafficMoE(-24.4%)与ASNet(无预训练SOTA)各有道理，差异在于架构复杂度和知识来源(领域从零 vs 通用迁移)；本批 UTFormer(TIFS 2026)无预训练在 6 数据集达 87.79–99.99% 再添一例（对等性存疑：基线为冻结骨干+只训分类层） | medium |
| 多模态融合的收益与代价 | MM4flow (CCS 2025)、NetMamba+ (2026)、TrafficMoE (2026)：多模态（头部+载荷/多视图）融合带来显著增益（NetMamba+ 融合 +8.69% F1），是预训练模型性能的关键来源 | mmTraffic (2026)：证明模态对齐存在"对齐税"——全量对齐后单模态（仅长度）精度从 0.9887 降至 0.8624，融合收益伴随单模态能力退化 | 融合派声称多模态融合是无条件增益；mmTraffic 证明对齐过程会牺牲单模态表示质量，融合的净收益取决于任务与模态组合 | 模态对齐（尤其是跨模态互信息最大化类方法）可能过度压缩单模态特有信息，导致单模态性能下降；融合收益与对齐代价的平衡点随任务不同而不同（内容互补 vs 结构互补 vs 不确定性感知三种融合策略的适用条件各异） | undecided | 融合增益（NetMamba+ +8.69%）与对齐税（0.9887→0.8624）均为真实测量，但来自不同架构与评估协议，净收益的条件依赖性尚未被系统研究 | medium |
| 加密流量三类侧信道特征（包长/方向/时序）的效用排序 | COMST 2022 Survey：将包长度、包方向、包时间（packet length / direction / timing）并列为加密流量分析中最常用且最有效的三类特征 | TARL (JCN 2026)、HyTMTC (TNSM 2026)、Colossus (arXiv 2026)：三篇独立消融修正该排序——TARL 的 PCA 特征重要性中 IAT 类最高、length 类入选最少；HyTMTC 仅方向输入 F1 50.94%，远低于仅长度 80.07%/仅字节 90.55%；Colossus 方向/时序无叠加增益（包长确为最强单特征 0.7944 vs 方向 0.5855/时序 0.5560） | 综述的「三类并列最有效」论断与现代消融的效用排序不一致：方向类单独效用弱、时序类无稳定叠加增益，「最常用」被表述为「同等最有效」 | 「最常用」的文献统计被表述成了「同等最有效」的效用结论；现代消融显示边际贡献高度不均匀：方向类单独效用最弱、时序类条件依赖、包长类最稳定 | context_dependent | 三篇独立工作的消融一致指向「包长最强、方向弱」的排序修正（2026-09-19 批次）；原观点宜限定为「最常用」，效用排序按任务条件化 | medium |
| 真实世界 WF 攻击有效性是否成立 | Reality Check (arXiv 2026)：以 800K+ 真实 Tor 用户 trace 为开放世界非监控集，DF 达 π₁₀=0.956、召回 0.922，证明真实 Tor 开放世界下 WF 高度有效 | Conformal Prediction for Offensive Security (arXiv 2026)：引用 Juarez 2014 与 Cherubin 2022 的批评，称 WF 在真实世界是否有效尚不明确，可能仅对定向个体或受限网页成立 | 一方以大规模真实采集直接测出高攻击性能；另一方质疑既往真实世界评估的样本与场景偏差，认为结论无法外推 | 采样与目标集定义差异：Reality Check 的非监控集是真实用户流量、但监控目标仍为定向网站；Cherubin 类批评针对的是「对任意用户、任意网页普适」的强主张。两者口径不同，并不构成直接互斥 | context_dependent | 实证（真实 trace 高 π₁₀）与批评（外推性受限）各自成立（2026-09-19 批次）；当前证据支持「定向场景有效」，普适主张未被支持 | medium |
| 净化/恢复攻击对 WF 防御的可恢复性是否普适 | DTPN (WSDM 2025)：条件扩散净化无需重训即可让已有 WF 分类器在 AdvTraffic 类防御下恢复至 71.0% | Chameleon (arXiv 2026)：同口径评估中净化恢复攻击 DAAE 对既有防御有效（Palette 下 DF 回复至 83.67% F1、Adaptive Tamaraw 下 86.44%），但对 many-to-many 变形防御仅恢复至 23.86%（RF 35.19%） | DTPN 主张条件扩散净化为通用的攻击恢复手段；Chameleon 证明同类恢复攻击对多对多变形类防御失效 | 恢复能力取决于防御是否保留可逆对齐结构：对齐/扰动类防御的逆映射唯一，净化可找到稳定目标；many-to-many 变形使一个原始流量对应多个变形输出，逆映射不唯一，净化无稳定目标可循 | context_dependent | 恢复有效性依赖防御的可逆结构（2026-09-19 批次新证据）；对 many-to-many 变形类防御恢复失效，净化并非通用手段 | medium |

## 2026-10-21：NestTor 对浅层/深度比较的条件澄清

| 问题 | 新证据 | current_verdict | verdict_basis | verdict_confidence |
|---|---|---|---|---|
| ToP 上浅层分解系统优于字节/序列深模型，是否证明深度表征无效？ | [[03-paper-notes/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions|NestTor (TNSM 2026)]] 原生端到端 99.45% 对最强 FS-Net 87.46%；共用代理门控后 FS-Net 99.50% 与 NestTor 99.45% 的差异 CI [-0.36,0.46] 跨零；匹配 RF 结构实验支持独立边界 | context_dependent | 任务定义、决策结构与表示同时影响对照；该文不是统一 frozen encoder 的表示优劣实验，亦未复现全部任务上的深度失效 | high |

## 2026-10-26 待核验关系（不改变既有 verdict）

| 关系 | 候选论文 | 需要核验的条件 |
|---|---|---|
| 预训练收益 vs 非预训练路线 | HF-Transformer；GenETC；When Pre-Training Meets Contrast Learning | 需统一数据划分、冻结/微调口径和标注预算后比较 |
| 流量过滤/噪声处理是否总能提升分类 | Is the Data Really Noisy?；Fighting the Enemy Within | 需核验“噪声”定义、过滤策略和标签质量，避免把分布变化当作噪声 |
| WF 漂移适应与少样本防御的边界 | Drift-Aware Adaptive WF；Fooling Multi-Tab Browsing | 需核验开放世界、跨时间、跨浏览器和防御设置是否同口径 |


## 2026-11-18　待审核的条件差异

| 比较 | 表面张力 | 核对依据 | 当前判断 |
| --- | --- | --- | --- |
| [[03-paper-notes/2025-NIPS-Self-Supervised_Learning_of_Graph_Representations_for_Network_Intrusion_Detection\|GraphIDS]] / Anomal-E | v3 的收益在 v2 CIC 上缩小或逆转 | §4.2、表 3，聚合与图数据规模分母 | 按数据版本与规模比较，不能推出图联合训练总是占优 |
| [[03-paper-notes/2026-TIFS-HAD__Hierarchical_Adversarial_Defense_for_Network_Intrusion_Detection\|HAD]] / [[03-paper-notes/2026-COSINT-北邮时金桥\|COSINT 汇报]] | 正常参照局部紧密与严重时间漂移下失效 | HAD 表 XI–XII，报告第 18–25、27、31 页 | 相邻机制，任务和 FPR 量级不同 |
| [[03-paper-notes/2026-TDSC-CryptoFormer__Multi-Currency_Traffic_Classification_Via_Two-Stage_Transformer_Architecture\|CryptoFormer]] / 预训练基线 | 混合基准中有监督窄任务模型胜出 | 表 V、图 8；检查字段、数据与模型预算 | 限于同论文协议，待做等输入等训练预算对照 |
| [[03-paper-notes/2026-TDSC-Trustworthy_Traffic_Analysis_via_Large_Language_Models\|MPA-LLM]] / ARI-LLM | GÉANT 与 WS-DREAM 的指标排序不同 | §IV-B 表 V | 扩展稿中的条件差异，不能作为相互独立的证据票数 |

## 2026-11-18　深读证据补充

[[03-paper-notes/2026-S&P-CenRL__A_Framework_for_Performing_Intelligent_Censorship_Measurements|CenRL]] 摘要报实测平均约 2.5 倍，§6.2 报 2.75 倍。引用整体增幅前应先核对汇总分母。等预算下不同候选范围的实测对照提供部署场景证据，策略归因参考同候选池的 §5.1 受控比较。
<!-- evidence-governance:archive:end -->

## 2026-12-07　候选跨论文关系

| 议题 | 关系初判 | 相关命题 | 口径与候选问题 |
| --- | --- | --- | --- |
| 固定表征后的未知拒识与持续更新 | scope_difference | CLM-0701、CLM-0702 | [[03-paper-notes/2026-TON-FlowETC__Behavioral_Modeling_and_Adaptive_Decision_for_Encrypted_Traffic_Classification\|FlowETC]] Tables V–VII 使用已知应用与留出未知应用、比较类条件决策。[[03-paper-notes/2026-TDSC-AURORA-ETC__Lifelong_Encrypted_Traffic_Classification_Through_Self-Supervised_Pretraining_and_AutoML-Guided_Adaptation\|AURORA-ETC]] Table III 使用 24 个纵向窗口和同表示基线，可访问后来到达的标签并更新参数。候选问题是在共用同一表示、标签到达和预算时，决策更新能否解释部分短期适配收益。 |
| 跨环境网站访问识别与设备可关联性 | scope_difference | CLM-0705、CLM-0706、CLM-0713 | [[03-paper-notes/2026-TON-Learning_Invariant_Website_Fingerprints_Across_Heterogeneous_Encrypted_Proxy_Environments\|X-EPRINT]] §V 按网站访问作单位，[[03-paper-notes/2026-CCS-Large-Scale_Measurement_and_Real-World_Mitigation_of_Web_Browser_Fingerprinting_in_the_Wild\|Firefox 指纹防护测量]] Fig. 4 度量群体单例比例，[[03-paper-notes/2026-CCS-When_Tracking_Learns__Learning-Based_Browser_Fingerprinting_Under_Anti-Fingerprinting_Defenses\|LearnedFP]] Fig. 4 在给定图库度量设备回访 Top-1。后两项可以在同一防护人群分别测两个指标；跨代理网站标签属于另一项评估。 |
| 低误报关联的候选对与单流检测 | scope_difference | CLM-0709、CLM-0608、CLM-0609 | [[03-paper-notes/2026-CCS-Brewing_Under_Pressure__More_Realistic_Tor_Flow_Correlation_Considering_Low_FPRs\|ESPRESSO]] Fig. 7(a) 是双侧轨迹候选对、GTTCorr-All 的 ROC 工作点。[[03-paper-notes/2026-COSINT-北邮时金桥\|COSINT DHBCorr]] 第 48 页 Table 2 汇报双侧候选结果，[[03-paper-notes/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions\|NestTor]] Table VI 是单流分类及各自负类分母。前者可用作关联侧的邻近证据，单流冻结门限仍需单独验收。 |
| 恶意流量检测中的输入偏移与统计实体 | method_difference | CLM-0703、CLM-0704 | [[03-paper-notes/2026-CCS-Frequency-Domain_Mixing_Data_Augmentation_for_Malicious_Traffic_Detection\|Frequency-Domain Mixing]] Tables 2–3 改变流训练数据，误报按负流计算。[[03-paper-notes/2026-CCS-RT-MD__Host-Centric_Real-Time_Detection_of_Multi-Domain_DNS_Data_Exfiltration\|RT-MD]] Table 2 按主机汇聚可见 DNS 查询，误报按负主机计算。未来验证可在同一导航主机和同一组负样本下分别比较表示与聚合的贡献。 |

## 2026-12-08　跨论文融合复核

以下为候选关系。同行论文的差异用于界定机制和实验范围，引用按具体表图及适用条件。

| 研究议题 | 关系初判 | 命题 | 原文证据 | 可比性和替代解释 |
| --- | --- | --- | --- | --- |
| 漂移检测、阈值与参数更新 | scope_difference | CLM-0701、CLM-0702 | [[03-paper-notes/2026-TON-FlowETC__Behavioral_Modeling_and_Adaptive_Decision_for_Encrypted_Traffic_Classification\|FlowETC]] 用同类历史分类分布调拒识（§V-C、Tables VI/VIII）。[[03-paper-notes/2026-TDSC-AURORA-ETC__Lifelong_Encrypted_Traffic_Classification_Through_Self-Supervised_Pretraining_and_AutoML-Guided_Adaptation\|AURORA-ETC]] 用 24 个窗口测参数更新和预算（§V-A、Table III）。[[03-paper-notes/2026-arXiv-Improving_the_Reliability_of_Anomaly_Detection_for_Encrypted_OPC_UA_Traffic_over_Private_5G\|OPC5G]] 在同一冻结模型上比较稳定和变化场景（预印本 Fig. 2、§5）。 | 三者各自以流、纵向窗和已配置工控测试事件为单位，适配时可用标签与上下文不同。固定同一骨干、独立校准和相同标签预算，再区分决策适配和训练更新的增益。 |
| 流表示、训练变体与目标域访问 | scope_difference | CLM-0703、CLM-0705 | [[03-paper-notes/2026-CCS-Frequency-Domain_Mixing_Data_Augmentation_for_Malicious_Traffic_Detection\|Frequency-Domain Mixing]] Tables 2–3 改变恶意流训练样本。[[03-paper-notes/2025-TIFS-FG-SAT_Efficient_Flow_Graph_for_Encrypted_Traffic_Classification_Under_Environment_Shifts\|FG-SAT]] §IV–V 看选出的拓扑/时序关系在环境偏移下的表现。[[03-paper-notes/2026-TON-Learning_Invariant_Website_Fingerprints_Across_Heterogeneous_Encrypted_Proxy_Environments\|X-EPRINT]] Tables II–IV、VI 改变目标环境及样本访问，[[03-paper-notes/2024-TON-Website_Fingerprinting_on_Encrypted_Proxies__A_Flow-Context-Aware_Approach_and_Countermeasures\|CAWF]] 以流上下文分析加密代理访问。 | 恶意流标签、加密应用标签和网站标签之间属于条件对照。D1 的 Fig. 5 是平均 F1 与低误报召回可能背离的反证，X-EPRINT §V-C.2 的测试选阈值也限制上线比较，需单独用验证折。 |
| 同源行为特征的增量和融合顺序 | method_difference | CLM-0701、CLM-0401、CLM-0402、CLM-0403 | [[03-paper-notes/2026-TON-FlowETC__Behavioral_Modeling_and_Adaptive_Decision_for_Encrypted_Traffic_Classification\|FlowETC]] Table VII 分别去 PSD、FR，F1 为 0.9150/0.9196，对照完整 0.9242。[[03-paper-notes/2025-CCS-MM4flow__A_Pre-trained_Multi-modal_Model_for_Versatile_Network_Traffic_Analysis\|MM4flow]] 的 SFT 单视图把包长和字节按数据集分别比较。 | 多个同源派生统计和独立输入视图的消融回答不同问题。比较早融合与晚融合须匹配输入字段、骨干、采集源和训练预算，并单列流复用历史是否可见。 |
| 低误报与身份、配对、告警分母 | scope_difference | CLM-0704、CLM-0709、CLM-0714、CLM-0604、CLM-0608 | [[03-paper-notes/2026-CCS-Brewing_Under_Pressure__More_Realistic_Tor_Flow_Correlation_Considering_Low_FPRs\|ESPRESSO]] Fig. 7(a) 按 Tor 双侧候选对，[[03-paper-notes/2026-COSINT-北邮时金桥\|COSINT]] 第 48 页 Table 2 报另一种双侧候选口径。[[03-paper-notes/2026-TIFS-IPv6_Address_Correlation_Attacks_on_Encrypted_Traffic_via_Self-Supervised_Contrastive_Learning\|6Falcon]] Tables IV–VI 按临时地址候选对。[[03-paper-notes/2026-CCS-RT-MD__Host-Centric_Real-Time_Detection_of_Multi-Domain_DNS_Data_Exfiltration\|RT-MD]] Tables 1–2 按已知主机真值。[[12-research-fronts/tor-over-proxy-low-fpr-detection\|TorFront]] 记录了单流 ToP 的冻结 FPR 和阈值扫描。 | 引用时补齐原轨迹、候选对、主机或单流的分母。基率、标注覆盖率、观测点和阈值来源不同的结果，适于作设计参照。共享原轨迹的候选对、时间相关性和 NAT 汇聚都会影响有效独立样本数。 |
| 群体匿名、时间重识别与网站标签 | scope_difference | CLM-0705、CLM-0706、CLM-0713、CLM-0714 | [[03-paper-notes/2026-CCS-Large-Scale_Measurement_and_Real-World_Mitigation_of_Web_Browser_Fingerprinting_in_the_Wild\|Firefox 指纹防护测量]] Fig. 4 看人群单例和群组。[[03-paper-notes/2026-CCS-When_Tracking_Learns__Learning-Based_Browser_Fingerprinting_Under_Anti-Fingerprinting_Defenses\|LearnedFP]] Fig. 4/Table 2 看给定图库的真实回访，[[03-paper-notes/2026-TIFS-IPv6_Address_Correlation_Attacks_on_Encrypted_Traffic_via_Self-Supervised_Contrastive_Learning\|6Falcon]] 评估临时地址对。[[03-paper-notes/2026-TON-Learning_Invariant_Website_Fingerprints_Across_Heterogeneous_Encrypted_Proxy_Environments\|X-EPRINT]] 的预测对象是一次访问的网站。 | 在同一经授权样本可对照 singleton、组大小和时间重识别错误；同时记录设备级划分、时间间隔和候选分母。浏览器和代理改变时应另测网站标签的泛化。 |
| 匿名通信中的可用性与信任假设 | scope_difference | CLM-0707、CLM-0710 | [[03-paper-notes/2026-CCS-sPAR__(Somewhat)Practical_Anonymous_Router\|sPAR]] Tables 4–5 比较批处理端到端时延和算子投影。[[03-paper-notes/2026-CCS-Evaluating_Practical_Enumeration_and_Blocking_Attacks_on_the_Snowflake_Circumvention_System\|Snowflake 韧性测量]] Figs. 2–3、7–10 分开观测动态代理池和客户端会合体验。 | 两类系统都需报告使用者能否及时完成通信。安全假设分别取决于密码协议参与模型、代理池周转和受控网络观测。结论限于各自威胁模型与计时起止。 |
| 观测层与参考真值 | scope_difference | CLM-0708、CLM-0711、CLM-0712 | [[03-paper-notes/2026-CCS-PhantomChannel__A_Parasitic_Covert_Channel_via_a_Parsing-Boundary_Blind_Spot_in_BLE_Link-Layer_Traffic\|PhantomChannel]] Table 2、§7 查看 BLE 多种解码视图和设备兼容。[[03-paper-notes/2026-CCS-Recovering_Process_Variables_from_Industrial_Network_Traffic_via_Search-Based_Optimization\|PVParser]] Tables 2/4 以周期参照和 historian 核查工控明文。[[03-paper-notes/2026-TIFS-OceanWhisper__A_Covert_Communication_Scheme_for_Time-Varying_Underwater_Acoustic_Channels\|OceanWhisper]] Tables III–IV 在实测传播条件驱动的仿真报告码块与监听结果。 | 独立场景可共用的评价问题是监测端看到什么、谁提供真值和哪些环境影响度量。BLE 对端、工业字段、物理层码块采用各自的标注与适用范围。 |

### 可检验的融合问题

1. **优先验证决策和表示的贡献。** 同一授权数据上预注册独立采集/时间分组及未知类，锁定输入、骨干和训练预算。比较固定判决、冻结骨干更新判决、共享判决更新表示。若前两者在独立窗和固定负类预算上召回相当，窗口偏移不足以支持本条件下改变判决。若改表示后才恢复，则单纯阈值解释不足。依据 CLM-0701、CLM-0702 及 OPC UA 研究 Fig. 2。
2. **继续观察融合的反事实。** 以统一的可见流信息和历史访问条件分别做 PSD、FR、字节/时序单视图及等预算早/晚融合。按站点或日期独立留出并预先冻结门限，以固定 FPR 下的 TPR 和误报数衡量效果。若只在含可见历史的单一域改善，则把结论限定到这一访问条件。依据 CLM-0401–0403、CLM-0701 和 CLM-0703。
3. **待取得同源授权证据再测隐私和观测层。** 设备回访测试保留可核验的同设备真值，记录 OS、版本、访问预算和随机基线。监测测试按层记录可看到的输入和参考真值。若群组唯一率下降而回访表现持平，则只登记截面改善。依据 CLM-0706、CLM-0713 和 CLM-0714。

## 2026-12-28　跨条件反例（已签审）

[[mechanism-comparisons|33 组原文对照]] · [[experiment-register|实验记录]]

CLM-0802 的两项单视图对照、CLM-0803 的两个数据版本、CLM-0804 的两个校准折均能检验一条全称陈述。A 项只支持局部方向，B 项提供反例。两项共享研究谱系，有条件差异，三组均按 scope_difference 处理。不能把条件变化造成的排序改变写成相同条件下的直接矛盾。
