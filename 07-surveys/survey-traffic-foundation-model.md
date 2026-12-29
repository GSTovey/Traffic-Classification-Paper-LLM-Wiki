---
type: survey
topic: "Traffic Foundation Model"
status: evolving
created: "2026-05-27"
updated: "2026-12-07"
---

# 流量基础模型综述 (Survey: Traffic Foundation Model)

## 1. 综述范围

覆盖借鉴 NLP/CV 预训练大模型范式、在大规模流量数据上进行自监督预训练的流量分析模型，包括 BERT 类、MAE 类、SSM 类、多模态类、GPT 类和混合架构类方法。关注预训练策略、流量表示方案、微调方法和下游任务泛化能力。

## 2. 问题背景

流量分析领域面临标注数据稀缺、数据分布不平衡、跨任务泛化能力差等核心挑战。受 NLP/CV 领域"预训练 + 微调"范式成功的启发，研究者开始探索在大规模无标注流量数据上预训练通用流量表示模型，再通过微调适配各类下游任务。

核心问题包括：(1) 流量是"语言"还是"图像"？(2) 最优的预训练策略是什么？(3) 如何在保持性能的同时提升推理效率？(4) 数据规模和模型规模的 scaling law 是什么？

## 3. 技术分类

### 3.1 BERT 类（Encoder-only）

将流量字节序列视为类文本 token，使用 Masked Language Modeling (MLM) 或流量特定的掩码预测任务进行双向编码器预训练。

- **ET-BERT**：首个针对加密流量设计预训练任务的 BERT 模型
  - Datagram2Token 框架：BPE 编码 + MBM (Masked Byte-gram Modeling) + SBP (Same-position Bag Prediction)
  - 5 个加密流量分类任务上全面超越现有方法
  - 局限：30GB 预训练数据，500K 步训练
  - 论文笔记：`[[03-paper-notes/2022-WWW-ET-BERT__A_Contextualized_Datagram_Representation_with_Pre-training_Transformers_for_Encrypted_Traffic_Classification]]`

- **PERT**：Payload Encoding Representation from Transformer
  - 类似 ET-BERT 的 BERT 预训练框架
  - 论文笔记：待补充

### 3.2 MAE 类（ViT / Encoder-only）

将流量表示为二维矩阵（如灰度图像），使用 Masked Autoencoder 范式进行高比例掩码重建预训练。

- **YaTC**：首次将流量分析建模为视觉任务而非 NLP 任务
  - MFR (Multi-Level Flow Representation) 矩阵：byte/packet/flow 三级信息显式编码
  - Packet-level attention + Flow-level attention 分层注意力机制
  - 90% 最优掩码率验证了流量数据的高冗余性（远高于 NLP 的 <20%）
  - 在 5 个数据集上以大幅优势超越 BERT 类方法（ISCXTor2016 F1 从 80% 提升至 99.72%）
  - 迁移学习能力显著：Cross-Platform F1 提升 12.42%，而 ET-BERT 和 PERT 提升不到 1%
  - 论文笔记：`[[03-paper-notes/2023-AAAI-Yet_Another_Traffic_Classifier_a_Masked_Autoencoder_Based_Traffic_Transformer_With_Multi-level_Flow_Representation]]`

### 3.3 SSM 类（State Space Model）

使用 Mamba 等状态空间模型替代 Transformer，以线性时间复杂度建模流量序列。

- **NetMamba**：首个将 Mamba 应用于网络流量分类的工作（2024 arXiv 预印本）
  - 单向 Mamba 架构 + MAE 预训练（masked stride reconstruction）
  - Stride-based 流量表示：1D stride cutting 保留序列语义，优于 2D patch splitting
  - 综合流量表示：保留头部+载荷信息（N_h=80, N_p=240），IP 匿名化，字节平衡
  - 参数量最少（2.2M），推理速度比 Transformer 快 60 倍
  - 6 个数据集 3 类任务上准确率均超 90%，部分超 99%
  - 与 NetMamba+ (2026) 为不同作者团队的独立工作
  - 论文笔记：`[[03-paper-notes/2024-ICNP-NetMamba__Efficient_Network_Traffic_Classification_via_Pre-training_Unidirectional_Mamba]]`

- **NetMamba+**：融合多模态表示的 Mamba 流量分类框架
  - 融合多模态表示（payload + packet length）
  - 标签分布感知微调（LDA loss）
  - 推理吞吐量比最佳 Transformer baseline 高 1.7 倍
  - 局限：CSTNET-TLS1.3 时序划分准确率下降 8.47%，payload 贡献不稳定
  - 论文笔记：`[[03-paper-notes/2026-arXiv-NetMamba+__A_Framework_of_Pre-trained_Models_for_Efficient_and_Accurate_Network_Traffic_Classification]]`

### 3.4 多模态类

将流量划分为多种互补模态，分别预训练后通过 cross-attention 融合。

- **MM4flow**：首次明确划分 payload byte stream 和 packet length sequence 两种互补模态
  - 77.6 TB 真实流量预训练（比现有方法大 3 个数量级）
  - BERT-bytes + BERT-ps 双编码器 + cross-attention 融合
  - 加密隧道网站识别准确率提升 84%
  - 关键发现：byte-level 编码优于 2-gram（避免 mask 信息泄露）
  - 局限：8 块 RTX 6000 Ada，350 小时预训练
  - 论文笔记：`[[03-paper-notes/2025-CCS-MM4flow__A_Pre-trained_Multi-modal_Model_for_Versatile_Network_Traffic_Analysis]]`

### 3.5 GPT / 自回归类（Decoder-only）

将流量建模为 token 序列，使用自回归生成（next token prediction）进行预训练。天然支持生成任务（流量生成、数据增强）。代表工作包括 NetGPT、TrafficLLM、TrafficGPT。

- **TrafficGPT**：突破 Token 限制实现高效长流量分析与生成
  - 线性注意力机制将 token 长度从 512 扩展到 12,032，覆盖完整长流量
  - 可逆 token 表示：每包 = Start Token + Link Type + Time Interval (8B) + Hex Tokens，实现 pcap ↔ token 精确双向映射
  - 同一模型统一支持分类和生成两类任务
  - 分类 SOTA：平均 F1 提升 2%（CrossPlatform iOS 0.9863, Android 0.9498）
  - 生成质量高：判别器 F1 仅 0.6683（接近随机猜测 0.5），JS 散度 0.1605
  - 局限：TLS 流量生成存在 malformed Client Hello
  - 论文笔记：`[[03-paper-notes/2024-arXiv-TrafficGPT__Breaking_the_Token_Barrier_for_Efficient_Long_Traffic_Analysis_and_Generation]]`

### 3.6 多实例 Transformer 类

将 flow 中每个 packet 视为独立实例（Multi-Instance Learning），通过分层注意力机制分别建模 packet 内部 token 关系和 packet 间关系。

- **MIETT**：Multi-Instance Encrypted Traffic Transformer
  - Two-Level Attention (TLA)：Packet Attention（intra-packet MHSA）+ Flow Attention（inter-packet MHSA）
  - TLA 复杂度 O(NL²d + LN²d)，比扁平化方案 O(N²L²d) 高效约 4.8 倍
  - 两个专用预训练任务：PRPP（Packet Relative Position Prediction）+ FCL（Flow Contrastive Learning）
  - CrossPlatform(Android) 上 F1 从 ET-BERT 的 67.70% 提升至 82.36%（+14.66%）
  - 局限：Packet 数量固定 N=5，packet 级 encoder 冻结
  - 论文笔记：`[[03-paper-notes/2025-AAAI-MIETT__Multi-Instance_Encrypted_Traffic_Transformer_for_Encrypted_Traffic_Classification]]`

### 3.7 结构感知预训练类

针对流量数据 header 和 payload 的结构差异设计专用预训练策略，而非直接借用 NLP/CV 任务。

- **TraGe**：基于 Header-Payload 差异的通用数据包表示
  - Field-level Masking (MLM-FM)：用几何分布 Geo(p=0.7) 近似 header 字段长度分布，连续掩码保持字段完整性
  - Random Masking (MLM-RM)：适配 payload 非连续字节特性
  - Dynamic Masking：训练时动态生成掩码位置，防止过拟合
  - 应用分类 F1 超越 SOTA 最高 6.97%，服务识别 F1 93.31%
  - 局限：仅处理单包，未建模 packet 间关系
  - 论文笔记：`[[03-paper-notes/2025-IWQoS-TraGe_A_Generic_Packet_Representation_for_Traffic_Classification_Based_on_Header-Payload_Differences]]`

### 3.8 混合架构类

结合多种架构优势（如 Transformer + GNN、Encoder-Decoder 等），代表工作包括 Lens (T5-style)、PACKETCLIP。

### 3.9 异质性 MoE 预训练类

针对加密流量的内在模态异质性（头部 vs 载荷），使用稀疏混合专家（MoE）架构进行条件计算和专家特化预训练。

- **TrafficMoE**：异质性感知的混合专家加密流量分类框架
  - DFA 范式：解耦（异质 MoE 双分支）→ 过滤（不确定性感知过滤 UF）→ 聚合（条件聚合 CA）
  - 头部 MoE 分支 + 载荷 MoE 分支 + 全局 MoE 分支，三阶段稀疏路由
  - 不确定性感知过滤基于跨模态交互熵（Shannon 熵），抑制加密噪声 token
  - 条件聚合利用 MoE 路由概率作为隐式上下文信号，自适应融合而非静态加权
  - 预训练阶段使用双分支 MLM（头部 + 载荷独立），微调阶段使用交叉熵分类损失
  - 6 个数据集一致超越 baseline，ISCX-Tor 上 F1=97.65%（+6.49%）
  - 消融实验：预训练贡献最大（去除后 F1 暴跌 24.4%），异质 MoE 优于同质变体（-5.33%）
  - 局限：三阶段 MoE 结构参数量较大，未引入显式负载均衡损失
  - 论文笔记：`[[03-paper-notes/2026-arXiv-TrafficMoE__Heterogeneity-aware_Mixture_of_Experts_for_Encrypted_Traffic_Classification]]`

## 4. 发展脉络

| 时间 | 里程碑 | 代表工作 | 核心贡献 |
|------|--------|----------|----------|
| 2022 | BERT 范式引入 | ET-BERT | 首个加密流量 BERT 预训练模型 |
| 2023 | MAE 范式引入 | YaTC | 论证流量更像图像，90% mask ratio |
| 2024 | SSM 范式引入 | NetMamba | 首个 Mamba 流量分类模型，60x 推理加速，2.2M 参数 |
| 2024 | GPT 范式引入 | TrafficGPT | 线性注意力突破 512→12K token 限制，统一分类+生成 |
| 2025 | 多实例 Transformer | MIETT | Two-Level Attention 分层建模，PRPP+FCL 专用预训练任务 |
| 2025 | 结构感知预训练 | TraGe | Header-Payload 差异化 Field-level Masking，超越 SOTA 6.97% |
| 2025 | 多模态范式 | MM4flow | TB 级预训练，多模态融合 |
| 2026 | SSM 多模态 | NetMamba+ | 线性复杂度，1.7x 推理加速，LDA 微调 |
| 2026 | 系统分类 | Talk Like a Packet | 统一预训练-微调流水线，三维度分类 |
| 2026 | 异质性 MoE | TrafficMoE | DFA 范式（解耦-过滤-聚合），稀疏 MoE 条件计算 |

## 5. 代表论文列表

- ET-BERT (WWW 2022)：BERT 类，加密流量 BERT 预训练 — `[[03-paper-notes/2022-WWW-ET-BERT__A_Contextualized_Datagram_Representation_with_Pre-training_Transformers_for_Encrypted_Traffic_Classification]]`
- YaTC (AAAI 2023)：MAE 类，分层注意力 + MFR — `[[03-paper-notes/2023-AAAI-Yet_Another_Traffic_Classifier_a_Masked_Autoencoder_Based_Traffic_Transformer_With_Multi-level_Flow_Representation]]`
- MM4flow (CCS 2025)：多模态类，77.6TB 预训练 — `[[03-paper-notes/2025-CCS-MM4flow__A_Pre-trained_Multi-modal_Model_for_Versatile_Network_Traffic_Analysis]]`
- NetMamba+ (TON 2026)：SSM 类，Mamba + 多模态 — `[[03-paper-notes/2026-arXiv-NetMamba+__A_Framework_of_Pre-trained_Models_for_Efficient_and_Accurate_Network_Traffic_Classification]]`
- Talk Like a Packet (CommMag 2026)：系统分类，统一预训练-微调流水线 — `[[03-paper-notes/2026-CommMag-Talk_Like_a_Packet__Rethinking_Network_Traffic_Analysis_with_Transformer_Foundation_Models]]`
- Sweet Danger (SIGCOMM 2025)：揭示数据泄露和 shortcut learning — `[[03-paper-notes/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification]]`
- NetMamba (ICNP 2024)：SSM 类，首个 Mamba 流量分类，60x 加速 — `[[03-paper-notes/2024-ICNP-NetMamba__Efficient_Network_Traffic_Classification_via_Pre-training_Unidirectional_Mamba]]`
- TrafficGPT (arXiv 2024)：GPT 类，线性注意力 12K token，分类+生成 — `[[03-paper-notes/2024-arXiv-TrafficGPT__Breaking_the_Token_Barrier_for_Efficient_Long_Traffic_Analysis_and_Generation]]`
- MIETT (AAAI 2025)：多实例 Transformer，Two-Level Attention + PRPP/FCL — `[[03-paper-notes/2025-AAAI-MIETT__Multi-Instance_Encrypted_Traffic_Transformer_for_Encrypted_Traffic_Classification]]`
- TraGe (IWQoS 2025)：结构感知预训练，Header-Payload 差异化 Field-level Masking — `[[03-paper-notes/2025-IWQoS-TraGe_A_Generic_Packet_Representation_for_Traffic_Classification_Based_on_Header-Payload_Differences]]`
- TrafficMoE (arXiv 2026)：异质性 MoE，DFA 范式（解耦-过滤-聚合），稀疏 MoE 预训练 — `[[03-paper-notes/2026-arXiv-TrafficMoE__Heterogeneity-aware_Mixture_of_Experts_for_Encrypted_Traffic_Classification]]`
- BTRFormer (ICNP 2025)：MAE 类，AES 16 字节块式表征（BTR）+ 三层注意力预训练，6 数据集超 YaTC/ET-BERT，ISCXTor2016 F1 100% — `[[03-paper-notes/2025-ICNP-BTRFormer__Hierarchical_Learning_of_Encrypted_Traffic_Using_a_Masked_Autoencoder_with_Block-Based_Traffic_Representation]]`
- Odysseus (IWQoS 2026)：上下文级预训练，5 流短窗口三通道网格 + 包级/流级双重掩码 MAE + 上下文到单流蒸馏，OOD F1 最高提升 15.70%，1.87M 参数胜过 131.6M 的 LLM 基线 — `[[03-paper-notes/2026-IWQoS-Odysseus__A_Context-Level_Pre-training_Framework_for_Out-of-Distribution_Encrypted_Traffic_Classification]]`
- TARL (JCN 2026)：多任务预训练，MFM + 服务类型预测预训练 NT-BERT，共享 memory bank + 任务门控 adapter，四任务 F1 0.840–0.998、仅 13.1M 参数 — `[[03-paper-notes/2026-JCN-TARL__Multi-task_adaptive_representation_learning_for_secure_encrypted_traffic_analysis]]`
- CascadeNet (NSDI 2026)：生成式流量合成，flow 聚合时间序列 + 三层级联 GAN，时间模式保真度提升 41%~76%、训练/生成快 7.3×~25× / 9.2×~62× — `[[03-paper-notes/2026-NSDI-CascadeNet__Generating_Network_Traffic_with_High-Fidelity_Temporal_Patterns]]`
- MambaTIG (TDSC 2026)：SSM + 图自监督，良性-only 掩码图预训练 + 层内 Mamba 门控 + LSH 近邻检测，四数据集 F1 98.84–99.61%、GPU 时延降 66.7% — `[[03-paper-notes/2026-TDSC-MambaTIG__Fast_and_Robust_Encrypted_Traffic_Detection_Leveraging_Selective_State-Space_Masking]]`
- DQSA (TIFS 2026)：轻量 Transformer 多任务，任务门控路由 + 码本软量化注意力（O(L²)→O(LS)），免预训练即超预训练基线，ISCX 三任务 92.85/82.49/80.35 Acc — `[[03-paper-notes/2026-TIFS-DQSA_Dynamic_Quantized_Self-Attention_for_Multi-Task_Encrypted_Network_Traffic_Classification]]`
- UTFormer (TIFS 2026)：超轻量 Transformer，注意力 Top-K 动态 payload 蒸馏砍 90%–95% 字节 + 可微架构搜索，最小 106 KB、在线 10 Gbps、延迟 0.11 ms — `[[03-paper-notes/2026-TIFS-UTFormer__An_Ultra-Lightweight_Transformer_for_Traffic_Classification]]`
- HyTMTC (TNSM 2026)：混合骨干预训练，字节/包长/方向统一 token 序列 + 3 层 Mamba + 1 层 Transformer MLM，参数共享下 8.20M 参数 F1 94.99%，7 数据集平均 F1 95.03% — `[[03-paper-notes/2026-TNSM-HyTMTC__A_Pre-Training_Method_for_Multi-Scenario_Network_Traffic_Classification_With_Hybrid_Transformer-Mamba]]`
- PERO (CIKM 2026)：高效鲁棒后训练，轻量代理估损失 + CVaR 尾部选样，ET-BERT 的 F1_0.9 从 75.73% 提升到 87.63%、显存 −55.1% — `[[03-paper-notes/2026-arXiv-PERO__Efficient_Robust_Post-Training_Foundation_Models_for_Encrypted_Traffic_Classification]]`
- Pruned Traffic Trees (arXiv 2026)：协议结构化压缩模型族，以协议树图（PTG）为压缩单元，0.186M 参数保 Macro-F1 0.93、有效 GFLOPs 降 98.85% — `[[03-paper-notes/2026-arXiv-Pruned_Traffic_Trees__Native_Semantic_Compression_with_a_Protocol-Structured_Model_Family_for_Encrypted_Traffic_Classification]]`
- SoK Label Provenance (arXiv 2026)：标签溯源审计，14 个公开基准的标签证据记录 + 免训练准确率上界（继承式 ≤0.7589 vs 对齐式 ≥0.8956） — `[[03-paper-notes/2026-arXiv-SoK__Where_Do_Flow_Labels_Come_From__Auditing_Label_Provenance_in_Encrypted_Traffic_Benchmarks]]`
- TDDM-Melatt (CCS 2026)：记忆库 + 扩散增强，类条件扩散补长尾（TLS-120class F1 0.681，+9.98%），唯一取得统计显著增益的生成方法 — `[[03-paper-notes/2026-arXiv-TDDM-Melatt__A_Decoupled_Memory_and_Diffusion_Framework_for_Generalizable_Encrypted_Traffic_Classification]]`
- The Colossus with Feet of Clay (arXiv 2026)：PQC 评测，TLS 1.3 混合后量子密钥建立不消灭可学习性但摧毁跨密码域可靠性（YaTC 1.0000→0.3582） — `[[03-paper-notes/2026-arXiv-The_Colossus_with_Feet_of_Clay__Debunking_Encrypted_Traffic_Classifiers_under_PQC_Evolution]]`

## 6. 当前趋势

1. **从 GB 到 TB 的数据规模提升**：MM4flow 在 77.6 TB 数据上预训练带来显著增益，数据多样性比模型复杂度更重要
2. **多模态融合成为主流**：payload byte stream + packet length sequence 的双模态方案被多个工作验证有效
3. **效率优化受到关注**：Mamba 类线性复杂度架构开始被引入，NetMamba+ 推理吞吐量提升 1.7 倍
4. **Fine-tuning 策略精细化**：两阶段微调、标签分布感知损失（LDA loss）、原型对齐等策略被广泛采用
5. **数据泄露和 shortcut learning 被重视**：Sweet Danger 论文揭示了 per-packet split 数据泄露问题，促使社区重新审视评估方法
6. **异质性 MoE 架构兴起**：TrafficMoE 将稀疏混合专家引入流量分类，通过解耦头部/载荷的异质性建模、不确定性感知过滤和条件聚合，在 6 个数据集上一致超越现有方法，展示了 MoE 在流量基础模型中的潜力
7. **预训练输入的组织方式成为主要增益来源**：Odysseus 把预训练单元从单流扩展到"锚点流 + 邻近流"的 5 流上下文（双重掩码 MAE + 上下文到单流蒸馏，OOD F1 最高提升 15.70%），HyTMTC 把字节/包长/方向拼进同一条统一 token 序列并以 Mamba-Transformer 混合骨干预训练（7 数据集平均 F1 95.03%），BTRFormer 用 AES 块式表征 + 三层注意力 MAE 在 6 数据集超越 YaTC/ET-BERT。
8. **"预训练 → 部署"之间出现独立的高效化环节**：PERO 用轻量代理 + CVaR 尾部选样替代全量后训练（ET-BERT F1_0.9 75.73%→87.63%、显存 −55.1%），Pruned Traffic Trees 把压缩单元从权重换成协议树图（0.186M 参数保 Macro-F1 0.93、有效 GFLOPs 降 98.85%），与 UTFormer（106 KB、在线 10 Gbps）共同把后训练与压缩推向独立的研究环节。
9. **预训练必要性与跨域可靠性的条件化**：TARL 在严格流级划分下仍测得 3–5 点 F1 增益并约 200k 步饱和，DQSA 的未预训练量化注意力却在多任务上全面领先预训练基线；The Colossus with Feet of Clay 进一步显示预训练模型（YaTC）在 PQC 跨域迁移中退化最剧（1.0000→0.3582），SoK 的标签溯源审计给出免训练准确率上界，三者共同把"预训练是否必要、何时必要"推向条件化结论。

## 7. 关键争议

> 目前的预训练、模态与 token 结论按 [[pretraining-necessity]]、[[multimodal-fusion-strategy]] 和 [[tokenization-optimal]] 的签审快照引用。下文为历史讨论。

1. **流量是"语言"还是"图像"？**：BERT 类将流量字节视为 token（最优 mask ratio <20%），YaTC 论证流量字节更像像素（90% 最优 mask ratio）。两种范式各有优势，尚无定论。
2. **2-gram vs. Byte-level tokenization**：ET-BERT 使用 2-gram 编码，MM4flow 论证 byte-level 更优（2-gram 的 mask 可由相邻 token 推断），但系统对比不足。
3. **Payload 的价值**：NetMamba+ 消融实验显示 payload 在部分数据集上有帮助，在另一些数据集上反而有害；MM4flow 证明在加密隧道任务中 packet length 才是关键。
4. **预训练数据规模的边际收益**：从 GB 级到 TB 级提升显著，但更大规模（PB 级）是否还能带来增益尚不明确。
5. **Shortcut learning 的影响**：Sweet Danger 揭示的 per-packet split 数据泄露问题可能影响现有方法的真实性能评估。
6. **预训练是否必要？**：ASNet (TIFS 2025) 通过 WSA（无参数词义聚合器）和 CSS（类别约束语义分离器）使 BERT 无需从头预训练即在 5 数据集 7 任务上达到 SOTA，挑战了大规模流量预训练的必要性。如果预训练非必需，FM 范式的计算成本是否合理？

## 8. 未来方向

1. **Scaling Law 研究**：流量基础模型的模型规模和数据规模的增长分别带来怎样的性能增益？
2. **高速网络实时推理**：如何在保持基础模型性能的同时实现 10Gbps+ 网络上的实时推理？
3. **跨环境泛化**：不同 ISP、不同国家、不同时间段的域适应策略
4. **增量学习**：适应不断变化的网络环境和新型应用/攻击
5. **可解释性**：注意力权重能否揭示有意义的流量模式？
6. **Tokenization 优化**：设计更高效的编码方案，保留结构信息同时控制序列长度

## 9. 可用于写作的观点

- "流量分类本质上是对稀疏特征的模式识别，而非对全部内容的理解"——YaTC 90% 最优掩码率和 MM4flow 的 TB 级预训练规模均支持这一观点
- "流量字节更像图像像素而非自然语言词汇"——YaTC 的核心洞察，90% 最优 mask ratio 远高于 NLP 的 <20%
- "多模态融合优于单模态"——payload byte stream 和 packet length sequence 是互补的两种模态
- "从 GB 到 TB 的数据规模提升带来实质增益"——MM4flow 在多个任务上显著优于 GB 级预训练模型
- "结构感知至关重要"——显式建模流量的层次结构比让模型隐式学习更高效
- "Shortcut learning 是表示学习的隐性威胁"——Sweet Danger 揭示 frozen encoder 模型性能降至 30-40%

## 10. 待补充论文

- PERT (ITU 2020)
- NetGPT
- TrafficLLM
- Lens (T5-style)
- PACKETCLIP
- Flow-MAE
- CoMask

### 2026-10-09 CCF-A 深度分析同步

- [[03-paper-notes/2025-NIPS-Gated_Attention_for_Larg]]：补充门控注意力、稀疏性和 attention sink-free 设计的机制证据；它是通用模型结构论文，不能直接当作流量任务结果。
- [[03-paper-notes/2026-NSDI-CascadeNet__Generating_Network_Traffic_with_High-Fidelity_Temporal_Patterns]]：补充高保真流量生成中的时间模式、多样性和“记忆 vs 生成”评估边界。

本节只记录可迁移的基础模型/生成模型机制，不把非流量任务的指标转写成流量分类结论。

---

## 相关研究前沿

- [[pretraining-necessity]] — 预训练必要性边界
- [[multimodal-fusion-strategy]] — 多模态融合策略
- [[tokenization-optimal]] — tokenization 最优方案

## 2026-10-26 新入库批次（待审核证据）

本节仅追加本批34篇论文的候选关联；不改变既有共识或权重。

| 年份 | 论文 | venue | 笔记 | 关联说明 |
|---:|---|---|---|---|
| 2026 | HF-Transformer: A Non-Pretrained Encrypted Network Traffic Classification Model Based on Packet Header Fields | INFOCOM | [[03-paper-notes/2026-INFOCOM-HF-Transformer__A_Non-Pretrained_Encrypted_Network_Traffic_Classification_Model_Based_on_Packet_Header_Fields]] | DOI: 10.1109/INFOCOM59046.2026.11571583；摘要/正文候选证据待审核 |
| 2026 | GenETC: Dynamic Graph-enhanced Fine-tuning for Encrypted Traffic Classification | TDSC | [[03-paper-notes/2026-TDSC-GenETC__Dynamic_Graph-enhanced_Fine-tuning_for_Encrypted_Traffic_Classification]] | DOI: 10.1109/TDSC.2026.3741875；摘要/正文候选证据待审核 |
| 2026 | Encrypted Network Traffic Classification Using Generative and Contrastive Self-Supervised Learning | TON | [[03-paper-notes/2026-TON-Encrypted_Network_Traffic_Classification_Using_Generative_and_Contrastive_Self-Supervised_Learning]] | DOI: 10.1109/TON.2026.3737411；摘要/正文候选证据待审核 |
| 2026 | KAN-Vis: Efficient and Lightweight Visual Technique for Network Traffic Classification Using Kolmogorov–Arnold Network | TON | [[03-paper-notes/2026-TON-KAN-Vis__Efficient_and_Lightweight_Visual_Technique_for_Network_Traffic_Classification_Using_KolmogorovArnold_Network]] | DOI: 10.1109/TON.2026.3722338；摘要/正文候选证据待审核 |
| 2026 | SRViT: A Robust Online Encrypted Traffic Classification Based on Vision Transformer | TON | [[03-paper-notes/2026-TON-SRViT__A_Robust_Online_Encrypted_Traffic_Classification_Based_on_Vision_Transformer]] | DOI: 10.1109/TON.2026.3699540；摘要/正文候选证据待审核 |
| 2026 | When Pre-Training Meets Contrast Learning: Few-Shot Encrypted Traffic Classification With Novelty Detection | TON | [[03-paper-notes/2026-TON-When_Pre-Training_Meets_Contrast_Learning__Few-Shot_Encrypted_Traffic_Classification_With_Novelty_Detection]] | DOI: 10.1109/TON.2026.3674624；摘要/正文候选证据待审核 |

## 2024–2026 四大安全顶会批次：流量表征与预训练（2026-11-03）

本批次补齐以下多模态、预训练和表示鲁棒性论文入口：

### 2024
- [[03-paper-notes/2024-CCS-Towards_fine-grained_webpage_fingerprinting_at_scale]]（CCS）：L3 笔记已完成；方法、实验、局限和证据边界见单篇笔记。
- [[03-paper-notes/2024-NDSS-Low-quality_training_data_only__A_robust_framework_for_detecting_encrypted_malicious_network_traffic]]（NDSS）：L3 笔记已完成；方法、实验、局限和证据边界见单篇笔记。
- [[03-paper-notes/2024-S&P-Real-Time_Website_Fingerprinting_Defense_via_Traffic_Cluster_Anonymization]]（IEEE Symposium on Security and Privacy (S&P) 2024）：L3 笔记已完成；方法、实验、局限和证据边界见单篇笔记。

### 2025
- [[03-paper-notes/2025-CCS-MM4flow__A_Pre-trained_Multi-modal_Model_for_Versatile_Network_Traffic_Analysis]]（ACM CCS 2025）：L3 笔记已完成；方法、实验、局限和证据边界见单篇笔记。
- [[03-paper-notes/2025-CCS-Swallow__A_Transfer-Robust_Website_Fingerprinting_Attack_via_Consistent_Feature_Learning]]（ACM CCS 2025）：L3 笔记已完成；方法、实验、局限和证据边界见单篇笔记。
- [[03-paper-notes/2025-CCS-Training_Robust_Classifiers_for_Classifying_Encrypted_Traffic_under_Dynamic_Network_Conditions]]（CCS）：L3 笔记已完成；方法、实验、局限和证据边界见单篇笔记。
- [[03-paper-notes/2025-CCS-Training_with_Only_1.0 ‰_Samples__Malicious_Traffic_Detection_via_Cross-Modality_Feature_Fusion]]（ACM CCS 2025）：L3 笔记已完成；方法、实验、局限和证据边界见单篇笔记。
- [[03-paper-notes/2025-S&P-Countmamba__A_Generalized_Website_Fingerprinting_Attack_via_Coarse-Grained_Representation_and_Fine-Grained_Prediction]]（IEEE S&P 2025）：L3 笔记已完成；方法、实验、局限和证据边界见单篇笔记。
- [[03-paper-notes/2025-S&P-TrafficFormer_An_Efficient_Pre-trained_Model_for_Traffic_Data]]（S&P）：L3 笔记已完成；方法、实验、局限和证据边界见单篇笔记。
- [[03-paper-notes/2025-USENIX-CertTA__Certified_Robustness_Made_Practical_for_Learning-Based_Traffic_Analysis]]（USENIX Security）：L3 笔记已完成；方法、实验、局限和证据边界见单篇笔记。

### 2026
- [[03-paper-notes/2026-NDSS-A_Hard-Label_Black-Box_Evasion_Attack_against_ML-based_Malicious_Traffic_Detection_Systems]]（NDSS）：L3 笔记已完成；方法、实验、局限和证据边界见单篇笔记。
- [[03-paper-notes/2026-NDSS-Beyond_RTT__An_Adversarially_Robust_Two-Tiered_Approach_for_Residential_Proxy_Detection]]（NDSS 2026）：L3 笔记已完成；方法、实验、局限和证据边界见单篇笔记。
- [[03-paper-notes/2026-NDSS-Cease_at_the_Ultimate_Goodness__Towards_Efficient_Website_Fingerprinting_Defense_via_Iterative_Mutual_Information_Minimization]]（NDSS 2026）：L3 笔记已完成；方法、实验、局限和证据边界见单篇笔记。
- [[03-paper-notes/2026-NDSS-Enhancing_Website_Fingerprinting_Attacks_against_Traffic_Drift]]（NDSS 2026）：L3 笔记已完成；方法、实验、局限和证据边界见单篇笔记。
- [[03-paper-notes/2026-NDSS-Huma__Censorship_Circumvention_via_Web_Protocol_Tunneling_with_Deferred_Traffic_Replacement]]（NDSS 2026）：L3 笔记已完成；方法、实验、局限和证据边界见单篇笔记。
- [[03-paper-notes/2026-USENIX-Towards_Practical_Few-shot_Multi-tab_Website_Fingerprinting]]（USENIX Security 2026）：L3 笔记已完成；方法、实验、局限和证据边界见单篇笔记。
- [[03-paper-notes/2026-USENIX-Tracegram__Framing_Trace-Level_Traffic_Analysis_with_Temporally-Aware_Multiple_Instance_Learning]]（USENIX Security 2026）：L3 笔记已完成；方法、实验、局限和证据边界见单篇笔记。

**使用边界**：上述入口用于定位论文和方法，不把单篇作者声称直接当作领域共识；数值结果须回到对应 MinerU 原文核对。


## 2026-11-18　新论文证据

| 论文或报告 | 关联与适用条件 |
| --- | --- |
| [[03-paper-notes/2025-arXiv-Versatile_yet_Efficient_Network_Traffic_Analysis__Offloading_Network_Foundation_Model_to_SmartNIC\|Nepco]] | 基础模型与硬件协同的实例。位置敏感的字节归因、采集前缀、完成率及过载对照是理解性能的条件。 |

## 2026-12-07　新入库论文

- [[03-paper-notes/2026-TDSC-AURORA-ETC__Lifelong_Encrypted_Traffic_Classification_Through_Self-Supervised_Pretraining_and_AutoML-Guided_Adaptation|AURORA-ETC]]（TDSC 2026）。在 AURORA-ETC Table III 的共享表征纵向对照中，ISCX-VPN 和 ISCX-Tor 于 W24 的 macro-F1 分别为 93.8% 和 89.5%。 PDF 第 13 页，§VI-A，Table III。已核验 `EV-20261207-0702`。

## 关联研究问题与对照

[[15-features/token-coverage|切词与有效字节覆盖]] · [[14-evaluation-protocols/matched-ablation|消融实验的可归因范围]] · [[13-datasets/cstnet-tls13|CSTNET-TLS 1.3 与 TLS-120]] · [[00-dashboard/research-workbench|研究工作台]]
