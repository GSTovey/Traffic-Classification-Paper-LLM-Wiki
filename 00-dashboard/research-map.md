# Research Map

[[signoff-20261228|2026-12-28 最终签审]] · [[deep-semantic-review|2026-12-29 深读笔记复核]]。旧数量与待审记录按当时版本保留。

[[00-dashboard/research-workbench|研究工作台]] · [[09-claims/evidence-review-20261228|命题复核与停用项]] · [[00-dashboard/iteration-20261228|全库迭代验收]]

本页面用于维护个人研究方向地图，所有链接指向知识库中实际存在的页面。

---

## 1. 核心研究主线

```text
网络流量数据
→ 加密流量分析
→ 流量表征学习与基础模型
→ 威胁检测与分类
→ 工程化安全监管与部署
```

---

## 2. 主要研究方向

### 2.1 流量检测与分类

- [[06-tasks/traffic-classification]] — 流量分类任务定义与方法演进
- [[encrypted-traffic-analysis]] — 加密流量分析核心问题
- [[06-tasks/malicious-traffic-detection]] — 恶意流量检测
- [[06-tasks/anomaly-detection]] — 异常检测
- [[06-tasks/tunnel-detection]] — 隧道检测
- [[06-tasks/website-fingerprinting]] — 网站指纹识别
- [[website-fingerprinting-defense]] — 防御机制与可比评估
- [[network-telemetry]] — 流式遥测与部署开销
- [[encrypted-traffic-detection]] — 加密流量检测
- [[app-fingerprinting]] — 应用指纹识别
- [[traffic-representation]] — 流量表征任务

### 2.2 表征学习与基础模型

- [[traffic-representation-learning]] — 流量表征学习核心范式
- [[traffic-foundation-model]] — 流量基础模型设计与训练
- [[few-shot-traffic-learning]] — 少样本流量学习

### 2.3 核心方法

- [[transformer]] — Transformer 架构在流量分析中的应用
- [[graph-neural-network]] — 图神经网络
- [[contrastive-learning]] — 对比学习方法
- [[self-supervised-learning]] — 自监督学习
- [[pre-training-finetuning]] — 预训练-微调范式
- [[multi-modal-fusion]] — 多模态融合方法
- [[convolutional-network]] — 卷积神经网络
- [[state-space-model]] — 状态空间模型（Mamba 等）

### 2.4 综述与对比

- [[survey-encrypted-traffic-analysis]] — 加密流量分析综述
- [[survey-traffic-foundation-model]] — 流量基础模型综述
- [[survey-website-fingerprinting]] — 网站指纹识别综述
- [[survey-malicious-traffic-detection]] — 恶意流量检测综述
- [[survey-few-shot-learning]] — 少样本学习综述
- [[dataset-comparison-table]] — 数据集对比表
- [[method-comparison-table]] — 方法对比表

---

## 3. Claims 与矛盾

- [[proposition-index]] — 可检验命题、适用范围和签审状态
- [[contradictions]] — 可比冲突、条件差异和研究演进
- [[claim-migration-map]] — 旧记录与新命题的复核映射

## 4. 研究前沿追踪

- [[12-research-fronts/index|13 条前沿及签审状态]] — 跟踪各专题的当前快照
- [[front-review-2026-11-18|本轮审核稿]] — 按前沿核对结果、反证和待验证条件

<details>
<summary>旧制入口与状态记录</summary>

## 3. Claims 与矛盾

- [[claims-index]] — 关键观点索引（33 条核心 Claims，含共识权重评分）
- [[contradictions]] — 论文间矛盾记录（13 组冲突，含裁决倾向）

---

## 4. 研究前沿追踪

- [[12-research-fronts/index|研究前沿索引]] — 全部活跃前沿总览
- [[payload-learnability]] — 加密 payload 的可学习性（converging ↓）
- [[representation-vs-shallow]] — 表征学习 vs 浅层模型（diverging ↔）
- [[pretraining-necessity]] — 预训练范式的必要性边界（diverging ↔）
- [[wf-attack-defense-limit]] — WF 攻防的极限与新范式（diverging ↔）
- [[multimodal-fusion-strategy]] — 多模态融合的最优策略（converging ↑）
- [[tokenization-optimal]] — 流量 tokenization 最优方案（diverging ↔）

---

</details>

---

## 5. 待扩展方向

以下方向尚无独立页面，可后续逐步创建：

**概念页**：vpn-traffic-classification、tor-traffic-classification、intrusion-detection、malware-detection、dns-security、network-privacy、iot-security

**方法页**：meta-learning、attention-mechanism、autoencoder、random-forest、fingerprinting-methods、data-augmentation

**任务页**：（当前已覆盖主要任务方向）

**综述页**：（当前已覆盖主要综述方向）


## 2026-11-18　新方向与汇报索引

流式测量和资源分解从 [[04-concepts/network-telemetry|网络流式遥测]] 进入。核心篇目为 [[03-paper-notes/2025-NIPS-Self-Supervised_Learning_of_Graph_Representations_for_Network_Intrusion_Detection|GraphIDS]]、[[03-paper-notes/2026-TIFS-HAD__Hierarchical_Adversarial_Defense_for_Network_Intrusion_Detection|HAD]]、[[03-paper-notes/2026-S&P-SaTor__Exploring_Satellite_Routing_in_Tor_to_Reduce_Latency|SaTor]]、[[03-paper-notes/2025-arXiv-Versatile_yet_Efficient_Network_Traffic_Analysis__Offloading_Network_Foundation_Model_to_SmartNIC|Nepco]]、[[03-paper-notes/2026-TON-Post-Sketch_Machine_Learning_for_Accurate_Flow-Size_Estimation_Across_Sketch_Structures|PS-ML]]、[[03-paper-notes/2026-TON-SEDMS__Space-Efficient_Dynamic_Metric_Selection_for_Streaming_Telemetry_in_Edge_Networks|SEDMS]]、[[03-paper-notes/2026-TDSC-CryptoFormer__Multi-Currency_Traffic_Classification_Via_Two-Stage_Transformer_Architecture|CryptoFormer]]。低误报、RTT 条件及计算开销的对照见 [[03-paper-notes/2026-COSINT-北邮时金桥|COSINT 汇报]]。

## 2026-12-07　关联研究主题

- 固定表征后的未知拒识与持续更新。[[03-paper-notes/2026-TON-FlowETC__Behavioral_Modeling_and_Adaptive_Decision_for_Encrypted_Traffic_Classification|FlowETC]] Tables V–VII 使用已知应用与留出未知应用、比较类条件决策。[[03-paper-notes/2026-TDSC-AURORA-ETC__Lifelong_Encrypted_Traffic_Classification_Through_Self-Supervised_Pretraining_and_AutoML-Guided_Adaptation|AURORA-ETC]] Table III 使用 24 个纵向窗口和同表示基线，可访问后来到达的标签并更新参数。候选问题是在共用同一表示、标签到达和预算时，决策更新能否解释部分短期适配收益。
- 跨环境网站访问识别与设备可关联性。[[03-paper-notes/2026-TON-Learning_Invariant_Website_Fingerprints_Across_Heterogeneous_Encrypted_Proxy_Environments|X-EPRINT]] §V 按网站访问作单位，[[03-paper-notes/2026-CCS-Large-Scale_Measurement_and_Real-World_Mitigation_of_Web_Browser_Fingerprinting_in_the_Wild|Firefox 指纹防护测量]] Fig. 4 度量群体单例比例，[[03-paper-notes/2026-CCS-When_Tracking_Learns__Learning-Based_Browser_Fingerprinting_Under_Anti-Fingerprinting_Defenses|LearnedFP]] Fig. 4 在给定图库度量设备回访 Top-1。后两项可以在同一防护人群分别测两个指标；跨代理网站标签属于另一项评估。
- 低误报关联的候选对与单流检测。[[03-paper-notes/2026-CCS-Brewing_Under_Pressure__More_Realistic_Tor_Flow_Correlation_Considering_Low_FPRs|ESPRESSO]] Fig. 7(a) 是双侧轨迹候选对、GTTCorr-All 的 ROC 工作点。[[03-paper-notes/2026-COSINT-北邮时金桥|COSINT DHBCorr]] 第 48 页 Table 2 汇报双侧候选结果，[[03-paper-notes/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions|NestTor]] Table VI 是单流分类及各自负类分母。前者可用作关联侧的邻近证据，单流冻结门限仍需单独验收。
- 恶意流量检测中的输入偏移与统计实体。[[03-paper-notes/2026-CCS-Frequency-Domain_Mixing_Data_Augmentation_for_Malicious_Traffic_Detection|Frequency-Domain Mixing]] Tables 2–3 改变流训练数据，误报按负流计算。[[03-paper-notes/2026-CCS-RT-MD__Host-Centric_Real-Time_Detection_of_Multi-Domain_DNS_Data_Exfiltration|RT-MD]] Table 2 按主机汇聚可见 DNS 查询，误报按负主机计算。未来验证可在同一导航主机和同一组负样本下分别比较表示与聚合的贡献。

## 2026-12-08　跨论文融合复核

[[09-claims/contradictions#2026-12-08　跨论文融合复核|七组跨论文融合关系]] 覆盖表征、决策、融合顺序、观测尺度、隐私和部署约束。沿各论文 §9.6 回到原文表图及评估单位。
