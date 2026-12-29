---
type: method
name: "Contrastive Learning"
aliases: ["对比学习", "Contrastive Representation Learning"]
tags: ["representation learning", "self-supervised learning", "few-shot learning", "robust detection", "encrypted traffic analysis"]
created: "2026-05-27"
updated: "2026-12-07"
---

# Contrastive Learning

## 1. 方法定义

Contrastive Learning（对比学习）是一种表示学习范式，其核心思想是通过拉近正样本对（语义相近的样本）在特征空间中的距离，同时推远负样本对（语义不同的样本）的距离，从而学习到高质量、具有判别力的特征表示。对比学习不要求显式的类别标签（无监督对比学习），也可以利用标签信息构建正负样本对（监督对比学习，Supervised Contrastive Learning）。其关键组件包括：正负样本对构造策略、数据增强方法、以及对比损失函数（如 InfoNCE loss、Supervised Contrastive Loss 等）。在流量分析领域，对比学习主要用于预训练特征提取器，使其从大量无标注或少量标注的加密流量数据中学习到鲁棒的深层表示，从而支撑少样本场景下的快速检测和面对流量混淆时的鲁棒识别。

## 2. 方法解决的问题

对比学习在流量分析中主要解决以下问题：

- **标注数据稀缺**：加密流量分类需要大量标注样本，但获取成本高昂。对比学习可通过无标注数据预训练，再用少量标注数据微调，实现 Few-shot 学习
- **流量混淆与对抗攻击**：攻击者通过注入虚假数据包、添加时间延迟等策略混淆流量特征。对比学习通过针对性的数据增强使模型学习原始流量和混淆流量之间的不变特征，提升鲁棒性
- **特征空间优化**：传统方法的特征空间中同类样本可能分散、异类样本可能混淆。对比学习通过显式地拉近同类样本、推远异类样本来优化特征空间的判别能力
- **未标注数据利用不足**：大量未标注流量数据未被充分利用。无监督对比学习（如 masked sequence prediction）可从这些数据中学习通用表示
- **样本间语义不变性建模**：现有方法忽视了同一类别流量样本之间的语义不变性和共同特征，对比学习可显式捕获这些不变特征

## 3. 基本流程

1. **数据准备**：收集加密流量数据（标注和/或未标注），进行流分割和特征提取
2. **数据增强 / 正负样本对构造**：通过特定策略生成正样本对和负样本对。常见方式包括：(a) 对原始流量施加模拟混淆操作（插入虚假包、添加延迟）生成增强样本，将原始与增强作为正样本对；(b) 利用类别标签将同类样本作为正样本、异类样本作为负样本；(c) 对图结构进行节点丢弃/边丢弃生成增强视图
3. **Encoder 预训练**：使用对比损失函数（如 InfoNCE loss）训练 encoder 网络（如 ResNet、Transformer、GNN 等），使正样本对的表示相似、负样本对的表示远离
4. **下游任务微调**：冻结或微调 encoder 参数，使用少量标注数据训练分类头，完成具体分类任务

## 4. 输入与输出

| 项目 | 内容 |
|---|---|
| 输入 | 加密流量的原始字节序列、包长度序列、包方向、Inter-Arrival Time (IAT) 等特征；或基于上述特征构建的语义属性矩阵（SAM）、流量交互图等结构化表示 |
| 输出 | 高质量的流量深层表示（embedding），可用于下游分类、检测等任务 |
| 适用任务 | 恶意加密流量检测、加密流量分类（应用识别、协议分类）、Few-shot 学习、混淆流量鲁棒检测、半监督流量分类 |

## 5. 典型模型或算法

- **InfoNCE Loss**：最常用的对比学习损失函数，通过 softmax 形式将正样本对的相似度相对于所有负样本进行归一化。公式为 $l_i = -\log \frac{\exp(\text{sim}(s_i, s_i') / \tau)}{\sum_{k} \exp(\text{sim}(s_i, s_k) / \tau)}$，其中 $\tau$ 为温度参数
- **Supervised Contrastive Loss**：监督对比学习损失，利用标签信息构建正负样本对，正样本为同类别不同实例，负样本为不同类别样本，结合 batch 内和 feature queue 中的样本
- **SimCLR 框架**：通过数据增强生成正样本对，使用 projection head 解耦对比学习目标和 encoder 特征学习目标
- **MoCo 框架**：使用 momentum encoder 和 feature queue 扩充负样本来源，缓解 batch 大小受限的问题
- **SmartDetector**：针对恶意加密流量检测的对比学习框架，使用 Semantic Attribute Matrix (SAM) 作为流量表示，ResNet-50 作为 encoder，模拟攻击者混淆策略进行数据增强
- **CoMask**：整合监督对比学习（SCL）和掩码序列预测（MSP）的半监督框架，通过交替训练策略协同利用标注和未标注数据
- **MT-DEGCL**：在流量交互图上应用图对比学习（Graph Contrastive Learning），通过节点丢弃和边丢弃增强提取鲁棒的流级表示
- **STAR**：面向零样本网站指纹的跨模态对比学习框架。采用双编码器架构，将加密流量轨迹（traffic modality）和爬取时的语义逻辑描述（logic modality）映射到共享嵌入空间。使用 **InfoNCE 对比损失**拉近配对的流量-逻辑嵌入、推远非配对样本，辅以分类损失（促进类间可分性）和类内一致性损失（促进同类流量嵌入聚集）。引入**结构感知数据增强**（Structure-aware Augmentation），对两种模态施加语义一致的扰动以提升泛化能力。训练数据为 150K+ 自动收集的流量-逻辑配对，在 1,600 个未见网站上零样本 top-1 准确率达 87.9%，结合 Tip-Adapter 少样本适配（每网站仅 4 条标注轨迹）top-5 准确率达 98.8%

## 6. 优点

1. **降低标注依赖**：可在无标注数据上预训练 encoder，再用少量标注数据微调，实现 Few-shot 学习（SmartDetector 在每类仅 1 个样本时 F1 达 87.11%）
2. **鲁棒性强**：通过针对性的数据增强（模拟混淆策略、图结构扰动），模型学习到对流量混淆和网络波动鲁棒的深层表示（SmartDetector 在 evasion attack 下 F1 超 93%）
3. **特征空间优化**：显式拉近同类样本、推远异类样本，使特征空间具有更好的判别能力（CoMask 平均 F1 比 ET-BERT 提升 3.3%）
4. **灵活的正负样本构造**：可结合标签信息（监督对比学习）或仅依赖数据增强（无监督对比学习），适应不同数据条件
5. **与其他任务互补**：可与掩码序列预测、多任务学习等策略结合，进一步提升表示质量（CoMask 的 MSP+SCL 交替训练、MT-DEGCL 的对比学习+多任务分类）
6. **通用性强**：对比学习框架可应用于多种 encoder 架构（CNN、Transformer、GNN）和多种流量分析任务

## 7. 局限

1. **训练开销较大**：对比学习预训练通常需要较长时间（SmartDetector 预训练 1338 秒），且 feature queue 和对比损失的计算增加了内存和计算开销
2. **温度参数等超参数敏感**：温度系数 $\tau$ 对性能影响显著（CoMask 中 $\tau=0.07$ 最优），不同数据集可能需要不同的最优超参数
3. **数据增强策略设计**：增强策略的质量直接影响对比学习效果，需要根据具体任务和攻击场景精心设计，缺乏通用的增强方案
4. **负样本质量**：负样本的数量和质量对对比学习至关重要，batch 大小受限时负样本不足可能影响性能
5. **类别不平衡敏感**：在类别严重不平衡的场景下，对比学习可能偏向多数类（CoMask 在 ISCX-nonVPN 上表现不佳）
6. **推理时间**：对比学习预训练的模型通常较复杂，推理时间可能高于传统方法（SmartDetector 测试时间 30.27ms，MT-DEGCL 推理时间 9.10ms）

## 8. 代表论文

| 论文 | 年份 | 使用方式 | 贡献 |
|---|---:|---|---|
| Robust Detection of Malicious Encrypted Traffic via Contrastive Learning (SmartDetector) | 2025 | 无监督对比学习预训练 + 监督微调 | 提出 SAM 流量表示和针对混淆策略的数据增强，在 evasion attack 场景下 F1/AUC 均超 93%，比 SOTA 平均提升 19.84%/18.17% |
| A Semi-Supervised Learning Framework for Encrypted Traffic Classification Based on Supervised Contrastive Learning and Masked Sequence Prediction Tasks (CoMask) | 2025 | 监督对比学习 + 掩码序列预测交替训练 | 首次整合 SCL 与 MSQ 用于加密流量分类，通过交替训练策略协同利用标注和未标注数据，平均 F1 提升 3.3% |
| MT-DEGCL: Multi-Task Encrypted Traffic Classification With Dual Embedding and Graph Contrastive Learning | 2026 | 图对比学习 + 多任务学习 | 在流量交互图上应用图对比学习（节点/边丢弃增强），联合流级和包级分类，ISCX-Tor 流级 F1 达 98.63%，包级 F1 达 98.10% |
| STAR: Semantic-Traffic Alignment and Retrieval for Zero-Shot HTTPS Website Fingerprinting (INFOCOM 2026) | 2025 | 跨模态对比学习（InfoNCE）+ 双编码器 + 结构感知增强 | 首次将零样本网站指纹建模为跨模态检索问题；双编码器分别处理流量模态和逻辑模态，通过 InfoNCE 对比学习在共享空间中对齐；发现三个跨模态对齐锚点（请求锚点、响应锚点、协议锚点）；在 1,600 个未见网站上零样本 top-1 准确率 87.9%，开放世界 AUC 达 0.963 |
| [[03-paper-notes/2026-TDSC-Learning_Flow_Semantics_for_Encrypted_Traffic_Analysis_A_Contrastive_Pre-training_Approach\|TACO]] | 2026 | 流语义保持增强 + 对比预训练 + 窗口切换 | §6.2 Table 2 在四个分类数据集报告 F1。§6.4 将流一致性、未见协议适配和开放世界评估分列。 |
| MH-Net (AAAI 2025) | 2025 | 多视图异构图 + 对比学习辅助任务 | 多视图对比表征增强加密流量分类，流级/包级任务高精度 |
| LitCVit (TIFS 2026) | 2026 | 自监督对比预训练（ntXent loss）+ ViT | 轻量级对比学习表征，低标注资源下的加密恶意流量检测 |
| FlowXpert (TMC 2026) | 2026 | 对比学习 + DBSCAN 聚类 + 伪标签学习 | 上下文感知流嵌入，增强 IoT 网络流量检测 |
| LotBoNC (AsiaCCS 2026) | 2026 | 自监督对比预训练打底（encoder dropout p=0.10 的增强方式是长尾场景的生死线），再接熵正则化最优传输伪标签与 EM 式原型/先验精化 | 长尾开世界（γ=10）下新类发现准确率保持 60.01%/57.55%/60.15%（最强开集基线 RoNeTC 降至 45.30%/38.14%/42.91%），最高领先 19.4 个百分点；无增强（p=0）时整体准确率骤降至 58.2% |
| CDWF (IWQoS 2026) | 2026 | 第一阶段用 SimSiam 式自监督对比预训练（stop-gradient 负余弦相似度 + 包级插入/删除/交换/翻转增强）学通用特征提取器，再依次做对抗域适配与少样本目标适配 | 三阶段均不可省：去自监督预训练 Precision 0.8615→0.7868、去域适配 →0.8113；5-tab 闭世界 N=10 时 P@5 75.80，相对超 SOTA 19.65% |
| TKG-ETA (IWQoS 2026) | 2026 | 在流式时序知识图谱上做时间感知消息传递 + 自监督时序对比学习，以正常流量演化轨迹的偏差判定恶意 | 完全无标注下 UNSW-NB15/ToN-IoT/CIC-IoT2023 的 Macro F1 达 88.51/89.95/91.17；CIC-IoT2023 比静态图自监督基线 Anomal-E（53.28）高 37.89 个百分点 |
| Odysseus (IWQoS 2026) | 2026 | 微调阶段集成流量感知增强 + 加权对比学习（TACL，温度 0.1、半正样本权重 0.5），与包级/流级双重掩码 MAE 预训练、分层注意力蒸馏协同 | 5 流短窗口上下文 + 双重掩码预训练使 6 个 OOD 场景中 5 个 rank 1（Cross-Time F1 90.05，比 YaTC 高 15.70 点）；消融中去预训练损失最大（90.05→81.40），其次为去 Intra-Flow Attn（−6.85）与去 AFP（−2.65） |
| Classification by Retrieval (JCN 2026) | 2026 | CNN/MLP 骨干用监督对比损失 + 交叉熵联合损失训练（均衡批 32 类 × 4 样本），冻结后的嵌入直接建立 HNSW 检索索引 | 检索式分类精度与 Random Forest 持平（macro F1 0.923 vs 0.925）而新类注入为秒级（快 2–3 个数量级）；训练 133 s vs 1270 s，索引内存 171 MB vs 1350 MB |
| MambaTIG (TDSC 2026) | 2026 | 良性-only 掩码图自监督预训练，损失为边级对比重构 L_con + 度回归 L_deg，掩码节点由 TIGPageRank 重要性课程调度 | 四个数据集 F1 98.84%/99.39%/99.49%/99.61% 均为 best-or-tied，说明恶意标签并非必要条件；跨分布迁移平均相对 F1 +56.29%、GPU 推理时延较其余方法平均降低 66.7% |
| GCLC (TIFS 2026) | 2026 | 流量交互图上用 GraphSN 编码 + 监督对比损失与中心感知损失联合训练（L = L_supcon + η·L_center），再以 Mahalanobis 距离 + eigengap 谱聚类发现新类 | 闭世界 AC 96.84%（次优 FG-Net 93.67%），开放世界移除 3 类后新类识别 ACC 95.02%（Velatin 83.67%）；损失消融 SupCon-only 90.41 → 双损失合用 93.42 |
| Argus (TIFS 2026) | 2026 | 对比学习自编码器（L = λr·Lr + λc·Lc，拉近同源、推远异源并保留 margin，CICIDD 上 λc=10/λr=0.01）学紧凑表征，其类条件重建损失分布用于细粒度漂移检测 | 极端概念漂移下 F1 保持 88.22%（监督式 FS-Net/ACID 崩至 31.55%/24.92%），跨子集波动仅 9.24%；"特征空间聚类 ∩ 物理空间宿主交互图"双空间一致性使漂移样本恶意性识别准确率 >97% |
| Chameleon (arXiv 2026) | 2026 | —（方法本体为 many-to-many 随机流量变形，未使用对比学习；评测侧纳入 Holmes 早期阶段攻击与 DAAE 配对 trace 恢复攻击） | 揭示"对对抗训练鲁棒 ≠ 对防御感知自编码器鲁棒"：DAAE 复原后 Palette/Adaptive Tamaraw 的攻击 F1 从 7.76%/13.58% 回升到 83.67%/86.44%，而 Chameleon 把 DF/RF 限制在 23.86%/35.19% |
| PERO (CIKM 2026) | 2026 | —（方法为 CVaR 式尾部样本选择性后训练，不含对比学习损失；以预训练骨干 ET-BERT/YaTC 为对象） | 轻量代理筛选 top-B 高损失样本后，USTC-TFC 上 F1_0.9 达 87.63%（MC-CVaR 75.73%、ERM 31.29%），GPU 显存 26.18→11.75 GB（−55.1%）、每轮 1.568→0.826 s |
| Pruned Traffic Trees (PTT) (arXiv 2026) | 2026 | 流级自监督对比（NT-Xent）：同流的两视图为正对、宏批次内其他流为负对，同流内不同包永不互为负样本 | 把压缩单元从权重换成协议树图：PTT-Lite 以 0.186M/0.481M 参数保留 Macro-F1 0.9325/0.9136，有效 GFLOPs 降 98.85%/98.78%、CPU 加速 8.75×/8.46×，超 GAT 0.0663/0.0821 |
| Understanding the Privacy-Preserving Potential of HTTP/2 (CCS 2026) | 2026 | —（防御本体为 HTTP/2 协议原语；评测攻击者之一 Holmes 的早期阶段采用对比学习） | 提出统一评测蓝图 BBQ：照搬 Tor 防御在 HTTP/2 上效果强依赖数据集；新防御 H2PC 在五个数据集保持攻击者 Macro-F1 ≤ 0.70 且 K* ≥ 7.3，延迟开销比 CL-Tamaraw 低 55–98%，H2PS 仅 1st-party 部署即达 K* ≥ 13.2 |

## 9. 与其他方法的比较

| 对比维度 | 监督学习方法 | Meta-Learning 方法 | 无监督预训练方法 | 对比学习方法 |
|---|---|---|---|---|
| 标注数据需求 | 大量 | 大量（预训练阶段） | 无 | 少量或无 |
| Few-shot 能力 | 否 | 是 | 否 | 是 |
| 对混淆的鲁棒性 | 差 | 差 | 一般 | 好（通过针对性增强） |
| 特征空间判别力 | 依赖标注质量 | 中等 | 较弱 | 强（显式拉近/推远） |
| 未标注数据利用 | 不利用 | 不利用 | 充分利用 | 充分利用 |
| 训练效率 | 高 | 中等 | 中等 | 较低（预训练耗时） |

## 10. 在流量安全领域的应用价值

- **快速响应新攻击**：当新型恶意加密流量出现时，对比学习预训练的 encoder 可仅用少量标注样本快速适配检测模型，大幅缩短从攻击发现到部署检测的时间
- **对抗流量混淆**：攻击者日益使用注入虚假包、修改包速率等策略逃避检测。对比学习通过模拟这些策略进行数据增强，使检测模型具备内在的鲁棒性
- **加密流量细粒度分类**：图对比学习结合多任务学习，可同时实现流级和包级的高精度分类，为网络取证和威胁分析提供更细粒度的信息
- **半监督场景下的高效利用**：在标注数据稀缺的实际网络环境中，对比学习与掩码预测等自监督任务结合，可最大化利用大量未标注流量数据
- **跨场景迁移**：在某一数据集或网络环境下预训练的对比学习模型，可通过微调快速迁移到新的网络环境和检测任务

## 11. 后续问题

- 如何设计更高效的数据增强策略，使其既能模拟真实攻击者的混淆行为，又不破坏流量的语义信息？
- 对比学习中的温度参数 $\tau$、负样本数量等超参数如何自适应调整以适应不同的流量数据分布？
- 在高速骨干网（10Gbps+）场景下，对比学习预训练模型的推理延迟是否可接受？如何进行模型轻量化？
- 图对比学习中的图增强策略（节点丢弃、边丢弃）是否可以结合流量的领域知识进行更精细的设计？
- 对比学习与大语言模型（LLM）等新型预训练范式的结合是否能进一步提升加密流量分析的表示质量？
- 在持续学习场景下，如何利用对比学习实现增量式的模型更新，避免对旧类别知识的遗忘？

## 2026-11-17　2026-COSINT-北邮时金桥 学术报告线索

[[03-paper-notes/2026-COSINT-北邮时金桥|2026-COSINT-北邮时金桥]]（第 23、44 页）包含两类带监督相似性目标。DHOR 以类别关系和类别对计数加权约束内积。DHBCorr 以真实关联对和困难负对构造三元组目标。两项工作分别使用类别与会话对应真值。可比较其与连续度量学习的关系，复现前需补核采样策略和训练配置。


## 2026-11-18　新论文证据

| 论文或报告 | 关联与适用条件 |
| --- | --- |
| [[03-paper-notes/2026-TIFS-HAD__Hierarchical_Adversarial_Defense_for_Network_Intrusion_Detection\|HAD]] | 双编码器用分层对比损失塑造正常、代理和恶意三种距离分布。FAR 正常性漂移给出适用边界。 |


### 2026-11-18　与报告的关联

HAD 的训练距离、DHOR 的有监督嵌入邻域、DHBCorr 的匹配距离服务不同输出。可先测试表示对正常负类尾部的影响，再检验给定表示时判定规则的增益。来源见 [[03-paper-notes/2026-TIFS-HAD__Hierarchical_Adversarial_Defense_for_Network_Intrusion_Detection|HAD]] §IV-C、§VII 及 [[03-paper-notes/2026-COSINT-北邮时金桥|COSINT 汇报]] 第 23–25、44–45 页。

## 2026-12-07　新入库论文

- [[03-paper-notes/2026-TIFS-IPv6_Address_Correlation_Attacks_on_Encrypted_Traffic_via_Self-Supervised_Contrastive_Learning|6Falcon]]（TIFS 2026）。6Falcon 在 D1 取 100 个标注 IPv6 地址适配、D5 测试时报告地址对 Recall 0.9134、F1 0.9201，真值依赖既有可标注子集。 PDF 第 9–10 页，§VI-A–B，Tables V–VI。已核验 `EV-20261207-0714`。

## 关联研究问题与对照

[[14-evaluation-protocols/split-independence|划分单位、预测单位与样本独立性]] · [[14-evaluation-protocols/environment-holdout|环境混杂与留出]] · [[00-dashboard/research-workbench|研究工作台]]
