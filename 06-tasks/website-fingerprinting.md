---
type: task
name: "Website Fingerprinting"
aliases: ["WF", "网站指纹", "网站指纹攻击"]
tags: ["traffic-analysis", "privacy", "anonymity", "Tor", "encrypted-traffic"]
created: "2026-05-27"
updated: "2026-12-07"
---

# Website Fingerprinting

## 1. 任务定义

Website Fingerprinting (WF) 是一种通过分析加密网络流量的元数据（如数据包大小、方向、时序等）来推断用户所访问网站的被动攻击技术。攻击者通常为本地窃听者（如 ISP、AS 或本地网络管理员），能够观察客户端与匿名网络入口节点之间的加密连接，但无法解密流量内容。

该任务包含两个方向：
- **攻击方向**：设计更准确、更鲁棒的分类器，在有/无防御条件下识别目标网站
- **防御方向**：设计流量混淆或整形方案，使攻击者无法从流量模式中区分不同网站

WF 的主要应用场景为 Tor 匿名网络，但也可扩展至 VPN、HTTPS 等加密隧道环境。

## 2. 输入与输出

| 项目 | 内容 |
|---|---|
| 输入 | 加密网络流量 trace（数据包的时间戳、方向、大小序列） |
| 输出 | **攻击**：网站标签（闭世界分类）或 monitored/unmonitored 判定（开世界检测）；**防御**：经过混淆/整形后的流量 trace |
| 评价指标 | **攻击**：Accuracy（闭世界）、Precision/Recall/AUC（开世界）、MMD（特征鲁棒性）；**防御**：攻击准确率降低幅度、Bandwidth Overhead (BOH)、Time Overhead (TOH)、信息泄露比特数 |

## 3. 主要挑战

1. **攻击鲁棒性不足**：现有攻击在不同网络条件（Guard Relay 位置、浏览器、采集时间）下性能显著下降，训练-测试条件不一致时准确率骤降
2. **防御与攻击的军备竞赛**：轻量级防御（如 WTF-PAD）被深度学习攻击（如 DF）攻破，强防御（如 BuFLO）开销过大无法实际部署
3. **流量表示的两难困境**：细粒度表示（packet direction sequence）信息丰富但易被防御干扰，粗粒度表示（统计特征）鲁棒但区分度不足
4. **开世界场景的高误报**：面对大量 unmonitored 网站时，攻击的 false positive rate 难以控制
5. **数据时效性问题**：网站内容和流量模式随时间演变，模型需频繁更新（10-14 天后准确率显著下降）
6. **实际部署差距**：大多数研究使用仿真防御评估，真实 Tor 网络中的效果可能不同
7. **零样本泛化**：传统监督方法无法处理训练时未见过的新网站

## 4. 常用方法

### 攻击方法

| 方法类别 | 代表方法 | 优点 | 局限 |
|---|---|---|---|
| 传统 ML + 手工特征 | k-NN、CUMUL (SVM)、k-FP (Random Forest) | 计算开销低，可解释性强 | 依赖专家特征工程，对防御流量鲁棒性差 |
| 深度学习 (CNN) | DF (Deep Fingerprinting)、AWF、Var-CNN | 自动提取特征，无防御场景准确率高（>98%） | 固定输入长度，对跨域迁移能力弱 |
| 时序增强 | Tik-Tok（direction + timing） | 引入时序信息提升区分度 | 对网络带宽变化敏感 |
| 鲁棒表示 + CNN | RF (TAM + CNN) | TAM 表示对 padding/delaying 鲁棒，多种防御下均保持高准确率 | 仍为监督学习，需大量标注数据 |
| GNN 图方法 | GFNC (节点分类) / GFGC (图分类 + CTDNE) | 建模流量的图结构关系，在 reload 和 DApp 场景下优于 CNN | CTDNE 嵌入生成计算开销大（~400 小时），在 Tor DApp 上不如传统方法 |
| 迁移学习 / 对比学习 | TF (Triplet Fingerprinting)、NetCLR | 支持跨条件迁移，减少标注需求 | 使用 direction sequence 表示，对防御极为脆弱（Front 下准确率 <30%） |
| 自监督 + Few-shot | Swallow (CIF + BYOL) | CIF 动态对齐不同网络条件分布，仅需 5 个标注样本/网站 | 对 Palette 等强正则化防御效果有限（约 10%） |
| 零样本跨模态检索 | STAR (双编码器 + 对比学习) | 无需目标网站流量，零样本识别 1600 个未见网站（87.9% top-1） | 依赖浏览器日志获取逻辑模态，未验证 Tor/VPN 场景 |

### 防御方法

| 方法类别 | 代表方法 | 优点 | 局限 |
|---|---|---|---|
| 随机 Padding (Obfuscation) | WTF-PAD | 开销低（BOH 64%，TOH 0%），实现简单 | 无法抵抗 adversarial training，DF 攻击准确率仍达 90.7% |
| 流量 Morphing (Obfuscation) | Front、Blanket | 通过流量变形隐藏特征 | 同样无法抵抗 adversarial training |
| 半双工 Burst | Walkie-Talkie | 带宽开销低（31%），DF 攻击仅 49.7% | 需修改浏览器为半双工模式，增加延迟（34%），对 timing 特征攻击脆弱 |
| 常量速率 (Regularization) | BuFLO、Tamaraw | 可证明安全性，攻击准确率 <17% | 开销极高（BOH >100%，TOH >40%），影响网络性能 |
| 流量正则化 | RegulaTor、Surakav | 开销适中（BOH ~80%），支持实时流量 | 泄露 informative features，RF 攻击准确率仍达 53%-80% |
| 流量拆分 | TrafficSliver、HyWF、CoMPS | 将流量分散到多条路径 | 无法防御观察完整流量的本地攻击者 |
| 聚类匿名化 | Palette (TAM + k-anonymity) | 唯一同时抵抗 AdvTrain、适应实时流量、掩盖 features、开销适中的防御；RF 攻击准确率降至 36.43% | 依赖预先构建的网站列表，每个网站仅分配到一个 anonymity set |

## 5. 常用数据集

| 数据集 | 网站数 | Trace 数/站 | 来源 | 说明 |
|---|---|---|---|---|
| DF95 (Sirinam et al.) | 95 | 1000 | Alexa Top 100 | 最广泛使用的闭世界数据集，含多种防御版本 |
| Wang100 (Wang et al.) | 100 | 90 | Alexa Top 100 (2013) | 较早的数据集，用于跨数据分布评估 |
| DF40000 (Sirinam et al.) | 40,716 | 1 | Alexa Top 50,000 | 开世界评估标准数据集 |
| STAR-200K | 200,000+ | 1 (配对) | Tranco Top 200K | 首个大规模跨模态 WF 数据集，含流量-逻辑对 |
| H&W-1600 | 1,600 | 40 | 公开数据集 (2025) | HTTPS 网站，用于 STAR 评估 |
| Swallow 自建数据集 | 100 | 100 | Tranco Top 100 (2024) | 8 个数据集，覆盖不同 Guard Relay 位置、浏览器、采集时间 |
| NORMAL_TOR (NOREFRESH/REFRESH) | 15 | 50 | Tor Browser 11.5.1 手动采集 | 正常网站 Tor 流量，含首次访问和 reload 两种场景（2023-TIFS） |
| DAPP variants (CHROME/TOR_NOREFRESH/TOR_REFRESH) | 15 | 50 | DApp 网站手动采集 | DApp 流量，含 Chrome 和 Tor 两种浏览器，含 reload 场景（2023-TIFS） |

## 6. 代表论文

| 论文 | 年份 | 方向 | 方法 | 数据集 | 核心结论 |
|---|---:|---|---|---|---|
| 2018-CCS-Deep_Fingerprinting_Undermining_Website_Fingerprinting_Defenses_with_Deep_Learning | 2018 | 攻击 | DF: 深层 CNN (8 Conv) + ELU/ReLU + BN | DF95, DF40000 | 首次用深层 CNN 攻破 WTF-PAD（90.7%），无防御 98.3% |
| 2023-USENIX-Subverting_Website_Fingerprinting_Defenses_with_Robust_Traffic_Representation | 2023 | 攻击 | RF: TAM 表示 + 2D/1D CNN + GAP | DF95, DF40000 | TAM 对 padding/delaying 鲁棒，9 种防御下均取得最高准确率，平均提升 8.9% |
| 2024-S&P-Real-Time_Website_Fingerprinting_Defense_via_Traffic_Cluster_Anonymization | 2024 | 防御 | Palette: TAM + 网站聚类 + super-matrix + 在线正则化 | DF95, Tranco Top 100 (真实 Tor) | 平均将 SOTA 攻击准确率降低 73.60%，RF 降至 36.43%，已实现为 Tor Pluggable Transport |
| 2025-CCS-Swallow__A_Transfer-Robust_Website_Fingerprinting_Attack_via_Consistent_Feature_Learning | 2025 | 攻击 | Swallow: CIF 动态对齐 + BYOL 自监督 + RobustAugment | 自建 8 数据集 + Wang100 + DF95 | 仅需 5 个标注样本/网站，Front 防御下 62.41%（NetCLR 18.40%），平均超越 SOTA 17.50% |
| 2025-INFOCOM-STAR__Semantic-Traffic_Alignment_and_Retrieval_for_Zero-Shot_HTTPS_Website_Fingerprinting | 2025 | 攻击 | STAR: 双编码器跨模态对齐 + InfoNCE + 结构感知增强 | STAR-200K, H&W-1600 | 首次零样本 WF，1600 个未见网站 top-1 87.9%，open-world AUC 0.963，揭示语义泄漏机制 |
| 2023-TIFS-Exploring_Uncharted_Waters_of_Website_Fingerprinting | 2023 | 攻击 | GFNC (GNN 节点分类) / GFGC (GNN 图分类 + CTDNE 时序嵌入) | NORMAL_TOR, DAPP variants (5 个自采数据集) | 首次探索 DApp 指纹识别和 reload 流量影响；GNN 在 reload 场景超越 AWF 27%，DApp 比传统网站更难被指纹识别（精度下降 25%） — `[[03-paper-notes/2023-TIFS-Exploring_Uncharted_Waters_of_Website_Fingerprinting]]` |
| [[03-paper-notes/2025-WWW-HOLMES&WATSON__A_Robust_and_Lightweight_HTTPS_Website_Fingerprinting_through_HTTP_Version_Parallelism]] | 2025 | 攻击 | HTTP 版本并行性（H123 指纹 + k-NN 惰性学习 + Wasserstein/LCSS 距离） | 自采 HTTPS 数据集（1.5TB+、220k 样本、80k 网站、12 场景） | 利用 HTTP/1.1 与 HTTP/2 并存的版本特性实现鲁棒且轻量的 HTTPS WF 攻击 |
| [[03-paper-notes/2025-WSDM-DTPN__A_Diffusion-based_Traffic_Purification_Network_for_Tor_Website_Fingerprinting]] | 2025 | 攻击 | 扩散模型流量净化（SDE score + UNetFormer） | DF95, CW100 | 从被防御扰动的 Tor 流量中重建纯净流量，显著提升下游 WF 攻击准确率 |
| [[03-paper-notes/2025-WWW-Beyond_Single_Tabs__A_Transformative_Few-Shot_Approach_to_Multi-Tab_Website_Fingerprinting_Attacks]] | 2025 | 攻击 | 数据增强 + 迁移学习 + 少样本微调（多标签分类） | 自采 Tor/Edge/Chrome 数据集, ARES | 首个系统性多标签页（multi-tab）少样本 WF 攻击 |
| [[03-paper-notes/2025-TIFS-WF-A2D_Enhancing_Privacy_With_Asymmetric_Adversarial_Defense_Against_Website_Fingerprinting]] | 2025 | 防御 | 非对称对抗训练（两阶段级联学习 + 包插入/填充/拆分） | FPD, SCD, MCD (QUIC 数据集) | 非对称对抗训练框架，攻击者模型规模受限时保持防御效果 |
| [[03-paper-notes/2026-TIFS-TrapFlow__Controllable_Website_Fingerprinting_Defense_via_Dynamic_Backdoor_Learning]] | 2026 | 防御 | 动态后门学习（标签一致投毒 + 触发模式优化 + LSTM 触发生成器） | Sirinam, Rimmer, DS-19, 自采 Tor 数据 | 通过后门触发实现可控的按需流量混淆防御 |
| [[03-paper-notes/2026-Access-Website_Fingerprinting_Techniques_Over_Tor_Network_A_Survey]] | 2026 | 综述 | 系统综述 | — | 系统梳理 Tor 上的 WF 攻击与防御技术、数据集与评估框架 |
| [[03-paper-notes/2026-IWQoS-CDWF__Few-Shot_Learning_for_Cross-Domain_Multi-Tab_Website_Fingerprinting]] | 2026 | 攻击 | CDWF 三阶段框架：流量增强自监督预训练 + 对抗域适配 + 少样本目标适配（混合 CNN-Transformer 骨干） | Meng Dataset, Deng Dataset, Defense Enhanced Dataset | 跨域多标签页少样本 WF：5-tab 闭世界 N=10 时 P@5 75.80（ARES 63.35），相对超 SOTA 19.65%；并发 tab 数未知时 Precision 72.37%（超最佳基线 32.94 个百分点），三阶段逐项消融均不可省 |
| [[03-paper-notes/2026-JCN-TARL__Multi-task_adaptive_representation_learning_for_secure_encrypted_traffic_analysis]] | 2026 | 攻击 | TARL：PCA 76 维流统计特征 16-bit 分词 → MFM + 服务类型预测预训练 NT-BERT → 共享 memory bank（cross-attention）+ 每任务 adapter 条件门控融合的多任务微调 | ISCXVPN2016, CICIDS2017, MAWI, JDWP | 四个加密流量任务一致超 8 个单任务/多任务基线（EWTC F1 0.840、NTID F1 0.954），参数量仅 13.1M；流级划分下预训练初始化仍带来 3–5 个 F1 点增益 |
| [[03-paper-notes/2026-PAM-A_Measurement_of_Genuine_Tor_Traces_for_Realistic_Website_Fingerprinting]] | 2026 | 测量 | 8 台 Tor 出口中继 13 周被动测量（利用首流 DNS 获真实标签），构建真实踪迹数据集 GTT23 并与 28 个合成 WF 数据集对照 | GTT23, BigEnough, GoodEnough | 首个真实 Tor 踪迹数据集：13,900,621 条电路 / 1,142,115 个域名，80% 域名只有 1 条电路；合成 WF 数据集存在四类系统性失真（约 70% 域名顶到 5,000 cell 采集上限、域名出现频率高 1–2 个数量级） |
| [[03-paper-notes/2026-TIFS-Data-Efficient_Cross-Domain_Few-Shot_Website_Fingerprinting_With_Unsupervised_Domain_Adaptation]] | 2026 | 攻击 | 三阶段无监督域适配：少辅助数据预训练 + softmatch 伪标签域适配 + 少样本微调 | AWF, DF, WFdrift84, WFdrift97 | 仅需 2500 条辅助样本即超 SOTA（WF 数据集 20-shot 97.37±0.07%），辅助数据需求减少约 95%、预训练启动时间压掉约 99%；伪标签域适配主要缓解时间漂移（WFdrift84/97 精度下降由 39.60% 收窄至 17.75%） |
| [[03-paper-notes/2026-TIFS-Stinger__A_Light-Weight_Website_Fingerprinting_Defense_Through_Poisoning_Packet_Sequences]] | 2026 | 防御 | Stinger 投毒式防御：MLP 生成器 + 代理 DF 分类器联合训练 P 序列诱导攻击模型过拟合，再用用户私密 secret 打乱输出映射 | DF Dataset, AWF Dataset, DF 开放世界子集 | DF/AWF 上仅 12.38%/6.74% 带宽开销即获 81.83/83.32 平均 SDR（开放世界 92.14%），效率比伪装式防御高一个量级；秘密泄露（Stinger-S）下防御基本失效 |
| [[03-paper-notes/2026-USENIX-Towards_Practical_Few-shot_Multi-tab_Website_Fingerprinting]] | 2026 | 攻击 | 把多标签页 WF 重构为 support 引导的逐类存在性检测：单标签页 support trace 生成类条件通道重加权向量调制混合 query 特征 | 自采多标签页数据集（50+25 网站）, WFlib 合成多标签页数据集, WTF-PAD, Front | 5-shot/5-tab 与 10-shot/5-tab 下 Novel P@k 相对 prior 方法提升超 300%；推理无需知道标签页数量（3-tab 微调模型在 2–5 tab 混合测试集 AUC 0.9612） |
| [[03-paper-notes/2026-arXiv-Chameleon__Robust_Defense_Against_Tor_Website_Fingerprinting_via_Many-to-Many_Traffic_Morphing]] | 2026 | 防御 | Chameleon many-to-many 随机流量变形，消除防御引入的可学习网页 trace 映射 | DF, DS-19, GTT23, Tranco | 揭示"抗对抗训练 ≠ 抗防御感知自编码器（DAAE）"盲区：DAAE 恢复后 Palette/Adaptive Tamaraw 上攻击 F1 回升至 83.67%/86.44%，而 Chameleon 把 DAAE 后 DF/RF 限制在 23.86%/35.19% F1（DF 数据集 130.60% 带宽 / 14.51% 时间开销） |
| [[03-paper-notes/2026-arXiv-CipherSight__Robust_Website_Fingerprinting_via_Record-Resource_Semantic_Supervision_under_Distribution_Shifts]] | 2026 | 攻击 | CipherSight：TLS 记录级表示 + 流内/流间分层注意力 + 训练期资源语义特权监督（P1/P2）与 LoRA 适配 | us0304, us0320, us0409, fr0409, sg0409 | 2,008 类闭世界 95.41%（超 VarCNN 3.25 pp）、16 天时移 92.99%、同日跨洲地理漂移 91.09%/90.59%、开世界 AUROC 97.64%；构建特权监督需 SSL key log，推理仍为 ciphertext-only |
| [[03-paper-notes/2026-arXiv-Conformal_Prediction_for_Offensive_Security]] | 2026 | 攻击 | 首次把共形预测系统性用于攻击侧：DF CNN + split CP 包装 WF 攻击（空预测集判非监控站点），CQR 用于 PPML 记录重建 | Adult, DF Tor dataset | CP 使 WF 攻击只需在监控站点上训练即可处理开放世界（α>0.015 时非监控流量预测集为空）；PPML 记录重建 α=0.1 下逐特征 coverage 0.91–1.00，DP ε=5 使攻击完全失效 |
| [[03-paper-notes/2026-arXiv-Mitigating_Proxy-Induced_Traffic_Drift_in_Website_Fingerprinting_via_Model-Agnostic_Traffic_Tailoring]] | 2026 | 攻击 | PA3 model-agnostic 流量裁剪：少量可解密探针流量提取 BIH 流大小模式 / 代理握手 n-gram / BSM 斜率比三类协议指纹并编译为 payload-agnostic 裁剪规则 | PA3 proxied website traffic dataset, Firefox 132-141 BIH dataset | 不改模型、不重训即可缓解代理诱导漂移：6 个 WF 模型在 6 个未见协议对上 F1 平均 +0.12（相对约 27%），最大单点增益 NetCLR VMess→Shadowsocks +0.411；通用数据增强不足以缓解代理层漂移 |
| [[03-paper-notes/2026-arXiv-SoK__Where_Do_Flow_Labels_Come_From__Auditing_Label_Provenance_in_Encrypted_Traffic_Benchmarks]] | 2026 | 综述 | SoK：十字段标签溯源审计框架 + 无需训练的平衡准确率上界与边界占比诊断量 | ISCXVPN2016, USTC-TFC2016, MIRAGE-2019, CSTNET-TLS1.3 | 审计 14 个公开基准：仅把标签构造从 access-level 继承改为 per-connection 证据，非第一方会话冲突率即从 0.4197 降至 0.0169；继承式基准准确率上界仅 ≤0.7589，对齐式 ≥0.8956 |
| [[03-paper-notes/2026-arXiv-The_Colossus_with_Feet_of_Clay__Debunking_Encrypted_Traffic_Classifiers_under_PQC_Evolution]] | 2026 | 攻击 | 受控配对基准对比 TLS 1.3 混合 PQC（X25519MLKEM768）与经典密钥建立，并用固定 DF 架构做包长/方向/时序特征归因 | Non-PQC Website Dataset, PQC Website Dataset, Tranco | PQC 漂移不消灭网站可学习性但系统性摧毁跨密码域可靠性：五分类器 Non-PQC→Hybrid-PQC 全部退化（YaTC 1.0000→0.3582、ET-BERT 0.9316→0.6255）且迁移方向非对称；包长是最强单侧信道但漂移侵蚀其优势 |
| [[03-paper-notes/2026-arXiv-Understanding_the_Privacy-Preserving_Potential_of_HTTP_2_Against_Webpage_Fingerprinting]] | 2026 | 防御 | BBQ 统一评测蓝图 + 基于 HTTP/2 原语的低开销防御 H2PC/H2PS（每流流控、多路复用、PING、103 Early Hints） | Amazon, BBC, Reddit, Udemy, Wikipedia | 已有 Tor 防御可在明文 HTTP/2 上近似复现但效果强依赖数据集；H2PS 仅在 1st-party 服务器部署即让 K* ≥ 13.2，4/5 数据集下行开销比最泄漏单服务器基线低 54–80%，无需 CDN 配合 |

## 7. 工程落地问题

1. **Tor Pluggable Transport 集成**：Palette 已实现为 Tor 的 Pluggable Transport 并在真实 Tor 网络中验证，但防御方案的部署需要修改 Tor 客户端和入口节点
2. **实时性要求**：防御方案必须在流量传输过程中实时处理（如 Palette 的 Trace Regularization），不能引入过大延迟
3. **数据采集成本**：攻击模型训练需要大量高质量流量数据，跨地域多节点采集（如 Swallow 使用 5 个城市的 Vultr 服务器）成本较高
4. **模型时效性维护**：网站流量模式随时间变化，攻击模型需定期更新；Palette 的 super-matrix 每 5 天更新一次
5. **带宽与延迟开销平衡**：防御方案需在安全性和网络性能之间权衡，Palette 的 84% BOH + 9% TOH 已接近实际可部署水平
6. **浏览器兼容性**：Walkie-Talkie 需要修改浏览器为半双工模式，限制了实用性；STAR 依赖 Chrome 浏览器日志
7. **大规模部署的可扩展性**：anonymity set 的构建和维护在网站数量增长时面临计算和存储挑战

## 8. 与其他任务的关系

- **Traffic Classification（流量分类）**：WF 是加密流量分类的特例，专注于网站级别的细粒度识别，可共享特征提取和分类技术
- **Encrypted Traffic Analysis（加密流量分析）**：WF 属于加密流量分析的子领域，其流量表示方法（如 TAM、CIF）可推广到其他加密流量分析任务
- **Network Anonymity（网络匿名性）**：WF 直接威胁 Tor 等匿名网络的隐私保护，防御 WF 是匿名网络设计的核心目标之一
- **Adversarial Machine Learning（对抗机器学习）**：WF 攻防中的 adversarial training 和对抗鲁棒性问题与计算机视觉中的对抗学习密切相关，但防御者可施加更大规模的扰动
- **Few-Shot / Zero-Shot Learning（少样本/零样本学习）**：Swallow 和 STAR 分别将少样本和零样本学习引入 WF，与通用机器学习的研究范式一致
- **Cross-Modal Learning（跨模态学习）**：STAR 将 WF 重新定义为跨模态检索问题，借鉴了 CLIP 等视觉-语言模型的对齐思想

## 9. 后续问题

- 如何设计同时具备迁移鲁棒性和对强正则化防御（如 Palette、Tamaraw）有效性的攻击方法？
- 能否将 STAR 的跨模态对齐思想应用于 Tor 流量场景（Tor 流量中是否也存在类似的语义-流量对齐锚点）？
- Palette 式聚类匿名化防御在更大规模网站（>10,000）和动态网站环境下的长期有效性如何？
- 如何在不依赖浏览器日志的前提下实现零样本或少样本的 WF 攻击？
- 多标签页浏览（Multi-tab Browsing）和页面内导航场景下的 WF 攻防效果如何？
- 语义泄漏（semantic leakage）是否是加密协议的根本性隐私缺陷？能否从协议设计层面消除对齐锚点？
- 自监督预训练模型（如 Swallow 的 BYOL encoder）能否作为通用的加密流量表示基础模型，迁移到其他流量分析任务？

## 2026-10-26 新入库批次（待审核证据）

本节仅追加本批34篇论文的候选关联；不改变既有共识或权重。

| 年份 | 论文 | venue | 笔记 | 关联说明 |
|---:|---|---|---|---|
| 2026 | Practical VPN Fingerprinting using Coarse Inference of Field Specifications in Data Channels | INFOCOM | [[03-paper-notes/2026-INFOCOM-Practical_VPN_Fingerprinting_using_Coarse_Inference_of_Field_Specifications_in_Data_Channels]] | DOI: 10.1109/INFOCOM59046.2026.11571535；摘要/正文候选证据待审核 |
| 2026 | Drift-Aware Adaptive Website Fingerprinting | TDSC | [[03-paper-notes/2026-TDSC-Drift-Aware_Adaptive_Website_Fingerprinting]] | DOI: 10.1109/TDSC.2026.3723526；摘要/正文候选证据待审核 |
| 2026 | Fooling Multi-Tab Browsing: Few-Shot Website Fingerprinting Attacks and Lightweight Obfuscation Defenses | TDSC | [[03-paper-notes/2026-TDSC-Fooling_Multi-Tab_Browsing__Few-Shot_Website_Fingerprinting_Attacks_and_Lightweight_Obfuscation_Defenses]] | DOI: 10.1109/TDSC.2026.3722663；摘要/正文候选证据待审核 |

## 2026-12-07　新入库论文

- [[03-paper-notes/2026-TON-Learning_Invariant_Website_Fingerprints_Across_Heterogeneous_Encrypted_Proxy_Environments|X-EPRINT]]（TON 2026）。X-EPRINT 在 CE-450×6 的目标环境完全留出实验中报告平均 F1 0.783，较该实验最强对照高 16.2%。 PDF 第 13 页，§V-D，Table VI。已核验 `EV-20261207-0705`。

## 关联研究问题与对照

[[13-datasets/ce450|CE-450×6 的环境留出]] · [[13-datasets/gtt23|GTT23 的真实出口与转换入口]] · [[16-research-problems/stopping-cost|提前判断能否在同一误报预算下节约实际等待？]] · [[00-dashboard/research-workbench|研究工作台]]
