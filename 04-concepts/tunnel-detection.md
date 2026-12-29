---
type: concept
name: "Encrypted Tunnel Detection"
aliases:
  - "加密隧道检测"
  - "Tunnel Detection"
  - "Encrypted Tunnel Traffic Analysis"
tags:
  - encrypted-traffic
  - tunnel-detection
  - traffic-classification
  - traffic-fingerprinting
  - network-security
created: "2026-05-27"
updated: "2026-12-07"
---

# Encrypted Tunnel Detection（加密隧道检测）

## 1. 定义

加密隧道检测是指检测和识别加密隧道流量（如 VPN、Tor、Shadowsocks、HTTPS 隧道等）的技术，核心目标包括：

- **隧道检测（Detection）**：判断流量是否经过加密隧道，区分隧道流量与正常直连流量
- **隧道分类（Classification）**：识别隧道中封装的应用类型或协议类型（如区分隧道中的 P2P、邮件、聊天等）
- **流分离（Flow Separation）**：从多流交织的加密隧道中恢复各原始流的 packet 序列
- **应用指纹识别（App Fingerprinting under Tunnels）**：在隧道场景下对具体应用进行细粒度识别

加密隧道隐藏了 payload 内容和真实目的地址，使得传统的 Deep Payload Inspection (DPI) 方法完全失效。然而，IP 层的统计特征（packet size、inter-arrival time、direction 等）在加密后仍然可观测，构成了隧道检测的主要信息来源。

## 2. 核心问题

1. **加密与可见性的矛盾**：隧道加密隐藏了 payload 和目的地址，但 packet 级别的统计模式仍然泄露信息。如何充分利用这些残留信号是核心挑战。
2. **单维度特征的局限性**：单一维度（如仅用流特征或仅用包特征）难以有效区分隧道流量与大量相似的正常流量，导致误检率高。
3. **多流交织问题**：隧道加密将多个应用的 packet 交织传输，传统 per-flow 分类方法无法直接应用，需要先完成流分离。
4. **混淆与反检测**：代理工具不断演进（padding、multiplexing、多层封装等），检测方法需要具备对混淆手段的鲁棒性。
5. **匿名流量的噪声问题**：Tor 等匿名网络通过 triple proxy 混合所有应用流量，引入大量 irrelevant packet noise，干扰分类准确性。
6. **隧道下的应用识别**：隧道的重新封装机制改变了流量特征（包长度变化、分片、冗余），使得传统应用指纹识别方法失效。

## 3. 主要技术路线

| 技术路线 | 核心思想 | 优点 | 局限 | 代表论文 |
|---|---|---|---|---|
| **检测（Detection）** | 建立正常协议的统计指纹，通过 anomaly score 偏离程度判断是否存在隧道；或利用多维度异构特征投票决策 | 无需 payload 内容；可配置误报率目标；多维度特征互补提升鲁棒性 | 需要纯净训练数据；单一协议指纹难以覆盖所有合法使用模式；不同恶意工具实现各异 | Dusi et al. (ICC 2008), MTBD (HPCC 2022) |
| **分类（Classification）** | 对匿名/VPN 隧道中的流量进行应用类型分类；通过短期表征学习和多模态融合抵抗隧道引入的噪声 | 可识别隧道中传输的具体应用类型；短期特征天然降低无关包噪声 | 受 irrelevant packet noise 影响严重；训练与测试环境不一致时性能下降；需要标注数据 | AN-Net (WWW 2024), Hartl et al. (ICMLA 2022) |
| **指纹（Fingerprinting）** | 利用嵌套协议栈中封装 TLS 握手的独特模式进行 protocol-agnostic 检测；或通过语义锚点和特征解耦在隧道下实现精准应用指纹识别 | 不依赖特定协议实现缺陷；可解释性强；语义锚点增强隧道下的特征学习 | multiplexing 有效降低检测率；需要并行流对训练数据；对长流和多应用并发场景泛化不足 | Xue et al. (USENIX 2024), DecETT (WWW 2025) |
| **稀疏 MoE + 异质性感知分类** | 将 header 和 payload 解耦为双分支稀疏 MoE，通过不确定性感知过滤抑制隧道封装引入的加密噪声，条件聚合动态融合跨模态特征 | 从静态同质建模转向异质性感知动态建模；自适应利用不同流量段判别特征；对 VPN/Tor 隧道流量有效 | 未专门针对隧道场景设计；MoE 路由可解释性有待提升 | TrafficMoE (He et al., arXiv 2026) |

### 技术路线详解

#### 路线一：检测（Detection）

核心范式是**统计指纹 + 异常检测**。Dusi et al. (2008) 的 Tunnel Hunter 方法通过为合法 SSH/SCP 流量建立 packet size 和 inter-arrival time 的直方图密度估计指纹，计算待检流的 anomaly score，以 <1% 的误报率检测 SSH 隧道中的 tunneling 流量。MTBD (2022) 进一步引入多维度异构特征（Flow/Host/Packet 三维），先通过流量突发模型过滤 85% 正常流量，再用投票决策机制提升检测精度至 99% F1。

关键特征维度：packet size、inter-arrival time (IAT)、direction、flow burst 模式、host 行为统计。

#### 路线二：分类（Classification）

核心挑战是**匿名/VPN 隧道中的多流混合与噪声**。AN-Net (2024) 针对 Tor 网络中 triple proxy 导致的 irrelevant packet noise 和 per-packet attribute noise，提出短期表征学习（short-term representation learning）配合高温自注意力机制（high temperature self-attention），在 75% 噪声注入下 F1 仅下降 2.39%。Hartl et al. (2022) 则解决更底层的 flow separation 问题——从加密隧道中多个流交织的 packet 序列中恢复各原始流，使用深度 LSTM + Viterbi 式 beam search 在合成数据上达 98% accuracy。

关键方法：短期序列表示、多模态融合（packet size + IAT + TTL + TCPFlag 等）、表征增强对抗噪声、序列级 anomaly detection。

#### 路线三：指纹（Fingerprinting）

两条子方向并行发展。一是**代理流量指纹检测**：Xue et al. (2024) 发现嵌套协议栈（nested protocol stacks）中封装的 TLS 握手具有独特的 3-gram 和 burst 模式，以此 protocol-agnostic 地检测混淆代理流量，在 ISP 真实流量上 FPR 仅 0.0544%。二是**隧道下应用指纹识别**：DecETT (2025) 引入 TLS 流量作为语义锚点（semantic anchor），通过双解耦模块（dual decouple）将隧道协议特征与应用语义特征分离，在 5 种加密隧道下实现 84%-94% F1 的应用识别。

关键创新：嵌套协议栈作为通用指纹、封装 TLS 握手检测、语义锚点增强、特征解耦表示学习。

## 4. 相关方法

- Statistical Fingerprinting - 统计指纹（直方图密度估计、Parzen 平滑）
- Anomaly Detection - 异常检测（anomaly score、阈值决策）
- Multi-dimension Feature Voting - 多维度异构特征投票决策
- Short-term Representation Learning - 短期表征学习
- High Temperature Self-Attention - 高温自注意力机制
- Multi-modal Fusion - 多模态融合
- Siamese Network - 孪生网络
- Gradient Reversal Layer (GRL) - 梯度反转层
- Feature Decoupling - 特征解耦
- Semantic Anchor - 语义锚点
- Burst Traffic Model - 流量突发模型
- Opcode Fingerprinting - 基于 OpenVPN 操作码字节模式的被动指纹识别
- ACK Fingerprinting - 基于 OpenVPN ACK 包大小和模式的被动指纹识别
- Active Probing - 主动探测，通过发送特定探测包验证服务身份
- N-gram Feature Extraction - N-gram 特征提取
- Chi-squared Test - 卡方检验
- Mahalanobis Distance - 马氏距离
- LSTM - 长短期记忆网络
- Beam Search - 束搜索
- Mixture of Experts (MoE) - 稀疏混合专家模型，TrafficMoE 用于解耦 header/payload 的异质性感知建模
- Uncertainty-aware Filtering - 不确定性感知过滤，TrafficMoE 用于抑制隧道封装引入的加密噪声
- Conditional Aggregation - 条件聚合，TrafficMoE 基于 MoE 路由概率的动态跨模态特征融合策略
- Hash-based Covert Carrier Filtering - 基于 SHA-256 哈希的隐蔽载体过滤，通过密钥控制伪随机载体子集选择构建隐蔽信道
- TCP State Inference - TCP 状态推断，LZR 用于识别非预期互联网服务的核心方法
- Protocol Fingerprinting - 协议指纹识别，LZR 和 GFW 用于检测异常协议部署
- Deferred Traffic Replacement - 延迟流量替换，Huma 用于实现 Web 协议隧道的行为真实性
- Active Probing - 主动探测，审查者通过重放和随机数据探测验证服务身份
- Popcount Entropy Detection - popcount 熵检测，GFW 用于检测全加密流量的统计规则

## 5. 相关任务

- Encrypted Traffic Classification - 加密流量分类
- Anonymous Traffic Classification - 匿名流量分类
- VPN Traffic Classification - VPN 流量分类
- App Fingerprinting - 应用指纹识别
- Website Fingerprinting - 网站指纹识别
- Proxy Traffic Detection - 代理流量检测
- Covert Channel Detection - 隐蔽信道检测
- Flow Separation - 流分离
- Internet Censorship and Circumvention - 互联网审查与翻墙

## 6. 代表论文

| 论文 | 年份 | 会议 | 核心贡献 | 局限 |
|---|---:|---|---|---|
| Detection of Encrypted Tunnels across Network Boundaries (Dusi et al.) | 2008 | ICC | 首次验证统计指纹（packet size + IAT 直方图）可检测加密 SSH 隧道中的 tunneling，合法 SSH/SCP 识别率 >98%，隧道阻断率近 90% | 无法识别隧道中的具体协议；需预设 SSH 认证方式；训练集采集周期长 |
| MTBD: HTTPS Tunnel Detection Based on Multi-dimension Traffic Behaviors Decision | 2022 | HPCC | 提出多维度（Flow/Host/Packet）异构特征投票决策框架，突发流量过滤 85% 正常流量，F1 达 99% | 不同恶意工具实现各异可能不适用所有场景；单一网络环境验证 |
| Separating Flows in Encrypted Tunnel Traffic (Hartl et al.) | 2022 | ICMLA | 首次研究加密 tunnel 中多流交织的 flow separation 问题，用 LSTM + Viterbi 式 beam search 恢复原始流，合成数据 accuracy 约 98% | 计算复杂度随流数指数增长；同类型同大小流理论上不可分 |
| AN-Net: an Anti-Noise Network for Anonymous Traffic Classification | 2024 | WWW | 提出短期表征学习 + 高温自注意力机制抵抗 irrelevant packet noise，多模态融合对抗 per-packet attribute noise，SJTU-AN21 F1 达 94.39% | 自建数据集验证；噪声模型假设简化（随机注入） |
| Fingerprinting Obfuscated Proxy Traffic with Encapsulated TLS Handshakes | 2024 | USENIX Security | 利用嵌套协议栈中封装 TLS 握手作为 protocol-agnostic 代理指纹，ISP 部署 30 天处理 1.1 亿+ flows，FPR 仅 0.0544% | multiplexing 将 TPR 降低 70%+；TLS 1.3 检测精度低于 1.2 |
| DecETT: Accurate App Fingerprinting Under Encrypted Tunnels via Dual Decouple-based Semantic Enhancement | 2025 | WWW | 引入 TLS 流量作为语义锚点，双解耦模块分离隧道特征与应用语义，5 种隧道下 F1 达 84%-94% | 需要并行 TLS-隧道流对训练；单应用假设；不涉及隧道检测 |
| OpenVPN is Open to VPN Fingerprinting (Xue et al.) | 2022 | USENIX Security | 提出两阶段框架（Opcode+ACK 被动指纹 + 活跃探测），在百万用户 ISP 网络中以极低误报率识别超 85% OpenVPN 流量，成功识别 41 个"混淆"配置中的 34 个 | 仅针对 OpenVPN 协议；活跃探测需要网络控制能力 |
| TrafficMoE: Heterogeneity-aware Mixture of Experts for Encrypted Traffic Classification (He et al.) | 2026 | arXiv | 提出 Disentangle-Filter-Aggregate 范式，双分支稀疏 MoE 解耦 header/payload，不确定性感知过滤抑制加密噪声，条件聚合动态融合；在 VPN/Tor 隧道流量分类上 6 个数据集一致超越 SOTA | 未专门针对隧道场景设计；MoE 路由可解释性有待提升 |
| Covert Channels (Zou et al.) | 2026 | CS | 提出基于 SHA-256 哈希的隐蔽载体过滤策略，通过密钥控制的伪随机载体子集选择构建网络隐蔽信道，使 ML 检测器的 AUC 从 1.0 降至接近 0.5 | 仅在办公网浏览和视频监控流量上验证；隐蔽容量受限于载体可用性 |
| LZR: Identifying Unexpected Internet Services | 2021 | USENIX | 通过对 IPv4 全网系统性测量，揭示协议部署的分散性（仅 3% HTTP 和 6% TLS 在 IANA 端口上），提出 LZR 系统以 5 次握手识别 99% 非预期服务 | 主要面向服务发现而非隧道检测；需主动扫描 |
| Huma: Censorship Circumvention via Web Protocol Tunneling | 2026 | NDSS | 通过延迟流量替换和显式用户模拟器解决 Web 协议隧道的流量指纹和行为不真实问题，保证审查不可观测性 | 带宽受限于模拟的浏览行为；依赖内容分块策略 |
| HINT: Enhanced detection of obfuscated HTTPS tunnel traffic using heterogeneous information network | 2025 | JCN | 构建异构信息网络（HIN + 元路径 + 异构图注意力 HAN）建模隧道流量的多维交互关系，结合 CNN-LSTM 显著增强混淆 HTTPS 隧道流量的检测能力 | HIN 构建依赖特征工程，计算开销高于统计方法 |
| Beyond RTT: An Adversarially Robust Two-Tiered Approach for Residential Proxy Detection | 2026 | NDSS | 提出对抗鲁棒的两层（two-tiered）住宅代理检测方法，突破传统 RTT 特征在代理检测中的局限，结合工程特征 + XGBoost/Transformer 流关联 | 依赖真实住宅代理样本构建（自采 15 个月 900GB、6.3M 连接） |
| QuicCourier: Leveraging the Dynamics of QUIC-Based Website Browsing Behaviors Through Proxy for Covert Communication | 2025 | TDSC | 利用 QUIC 网站浏览行为的动力学特征（run-length 序列生成模型 + 包填充/插入/替换）经代理封装构建隐蔽信道，绕过流量分类检测 | 隐蔽容量有限，需代理环境配合 |
| AdaDoHTool: A test-time adaptive framework for identifying DoH tunneling tools with unknown resolvers | 2026 | JCN | 把 DoH 隧道工具识别重构为跨 resolver 域的测试时自适应问题：TLS 应用数据记录长度序列 → Word2Vec 词向量 → TextCNN + KNN-aware loss 预训练 → 特征-标签记忆库在线更新 + KNN 投票，未知 resolver 上 0% 标注平均 0.7125、10% 标注 0.8463，移除记忆库在线更新后跌至 0.5886 | 训练期未见的 resolver 使输入分布偏移、离线模型泛化不足；记忆库在线更新与 KNN 邻居数 k 需按标注量调参（0% 标注 k=25 更优、10%/20% 标注 k=200 更优） |
| STUN comprehension-optional attributes as a covert channel: Design, implementation, and detection | 2026 | CS | 把任意以太网帧塞进 RFC 5389 规定"必须静默忽略"的 STUN 可选属性，用轮询解决服务器不能主动发包的非对称性，构建可绕过 Snort 3（47,143 条规则 0 告警）/Suricata 8/FortiGate/Palo Alto 的全双工 L2 隧道；再用属性值 Shannon 熵（4.5 bits）实现属性级 3646/3646 检出、0/1358 误报 | 检测精度受解析粒度制约：消息级检测器（Suricata 8 entropy 关键字，无 STUN 解析器）在 4.5 bits 下精度仅 41.2%，需升至 5.75 bits 才零误报但召回跌至 56.2%；合法流量中 42.6% STUN 消息本身带可选属性，使"含可选属性"类启发式失效 |
| MVPNalyzer: An Investigative Framework for Auditing the Security & Privacy of Mobile VPNs | 2026 | NDSS | 三阶段（采集/处理/分析）移动 VPN 冷启动审计框架，无人工交互测量 281 个 Google Play 应用（22 亿+ 安装）：61 个应用产生 10,552 条未加密流、29 个存在 DNS/SNI 泄漏、246 个应用联系 3,714 个追踪 URL；143/281 可被端口/字符串/nDPI 至少一种启发式识别，而 38 个应用显式宣称不可封锁 | 依赖人工交互脚本而非全自动探索（不使用 Monkey），应用覆盖可能受交互路径限制；可封锁性结论受三种启发式检测能力限制 |
| Iris: Expressive Traffic Analysis for the Modern Internet | 2026 | NSDI | 把多任务流量分析编译化：用户在 Rust 中定义 subscription，编译器将多个订阅融合去重为单条 match-action 流水线，128 个 IP 子网订阅仅 8.2% 吞吐损失、12 核 100 Gbps 零丢包；复刻 OpenVPN 指纹仅 194 行、视频分辨率估计 161 行（原固定功能工具为 5,708 行 Go） | 依赖 DPDK 与特定 NIC（Mellanox ConnectX-5），未评估其他硬件；编译时间随订阅规模增长；未在运营商级（400 Gbps）环境验证 |
| MIRAGE-DoH: Metamorphic Intelligence and Resilient AI Grid for Autonomous Governance of Encrypted DNS | 2026 | TNSM | 用"认知元代理 + 拓扑记忆 + 可变形密码 + 因果反事实 + 谱博弈"五个模块搭建自适应 DoH 防御框架，摘要声称平均检测准确率 97.8%、FPR 0.41%、推理 62 µs、密码形态切换 3.7 ms | 数据与实验不可复现（无数据集细节、划分协议、超参搜索与方差）；正文与各表数值互相矛盾，验证命令行为文中未定义的工具，"统一认知安全定理"无证明，实验证据可靠性存疑 |
| PA3: Mitigating Proxy-Induced Traffic Drift in Website Fingerprinting via Model-Agnostic Traffic Tailoring | 2026 | arXiv | 把代理协议差异导致的 WF 特征漂移归因于代理层插入的额外字节，用少量可解密探针流量提取 BIH 流大小模式/代理握手序列/BSM 斜率比三类结构指纹，编译成 payload-agnostic 裁剪规则；6 个 WF 模型在 6 个未见协议对上 F1 平均 +0.12（最大单点 NetCLR VMess→Shadowsocks 0.332→0.743） | 依赖可解密探针流量（受控环境 + 商业代理服务），纯被动场景不适用；仅覆盖 VMess/Shadowsocks/Trojan；假定目标协议已知，对词典外新协议的回退未讨论；未报告裁剪的运行时开销 |

## 7. 当前共识

> ToP 的固定阈值、误报分母、观测单位与适用条件见 [[tor-over-proxy-low-fpr-detection#当前研究认识]]。下列保留原有综合。

1. **加密不等于不可见**：payload 加密后，packet size、IAT、direction 等 IP 层统计特征仍然泄露大量信息，这是所有隧道检测方法的基础。
2. **多维度特征优于单维度**：MTBD 的实验明确表明，Flow/Host/Packet 三维投票决策显著优于任何单一维度（F1 从约 83%-91% 提升至 99%）。
3. **短期特征对匿名流量更鲁棒**：AN-Net 的实验表明，短期连续包更可能来自同一流，以此为基础的表征学习能有效抵抗 irrelevant packet noise。
4. **嵌套协议栈是结构性指纹**：Xue et al. 揭示了代理/隧道活动的根本共性——嵌套协议栈，比单个协议实现缺陷更难规避。padding 只能增大 burst，multiplexing 只能增加 round trip，这些是结构性限制。
5. **特征解耦是隧道下应用识别的关键**：DecETT 证明将隧道协议特征与应用语义特征显式解耦，比混合提取效果显著更好（尤其在复杂混淆隧道如 V2Ray 下差距约 20%）。
6. **异质性感知建模适用于隧道流量分类**：TrafficMoE (He et al., 2026) 证明将 header（确定性协议逻辑）和 payload（随机加密噪声）解耦为双分支稀疏 MoE，通过不确定性感知过滤抑制隧道封装引入的噪声，条件聚合动态融合，在 VPN/Tor 隧道流量分类上一致超越 SOTA，验证了异质性感知建模在隧道场景下的有效性。

## 8. 争议与矛盾

1. **隐私保护 vs 流量分析的对立**：隧道检测技术同时服务于网络安全（检测恶意隧道、数据泄露）和互联网审查（检测翻墙工具），其伦理边界存在争议。
2. **Protocol-agnostic vs Protocol-specific 的路线之争**：Xue et al. 主张利用嵌套协议栈的共性进行通用检测，但 DecETT 等工作表明针对特定隧道协议的专门设计在应用识别上效果更好，两者适用于不同层面。
3. **深度学习 vs 统计方法的取舍**：AN-Net 和 ET-Bert 等深度学习方法在标准数据集上精度更高，但对噪声极其脆弱（ET-Bert 在 75% 噪声下 F1 下降 64.6%）；统计方法（如 Tunnel Hunter）计算简单、可解释性强，但泛化能力有限。
4. **Flow separation 的理论极限**：Hartl et al. 指出当两个同类型同大小 flow 的 packet 恰好同时到达时理论上无法区分，这是信息论层面的固有限制。
5. **混淆对策的有效性评估**：Xue et al. 证明 padding 和 multiplexing 存在固有限制，但代理社区认为 stream multiplexing 已将 TPR 降低 70%+，是否构成"足够好"的防御取决于具体威胁模型。

## 9. 对我研究的价值

1. **特征工程的层次化思路**：从 Dusi 的二维特征到 MTBD 的三维异构特征再到 AN-Net 的多模态融合，特征设计从简单到复杂、从手工到自动的演进路径清晰。
2. **噪声建模的系统化方法**：AN-Net 将匿名流量中的噪声显式分为 irrelevant packet noise 和 per-packet attribute noise 两类，并分别设计对抗机制，这种分类建模思路值得借鉴。
3. **语义锚点的通用思想**：DecETT 的 TLS 语义锚点策略——在特征被混淆的场景下引入未混淆的参考信号辅助学习——可推广到多种特征退化场景。
4. **Protocol-agnostic 的设计哲学**：Xue et al. 利用嵌套协议栈共性而非单个协议缺陷的思路，为设计更具泛化性的检测方法提供了方法论启示。
5. **多阶段检测框架**：MTBD 的"轻量级规则过滤 + 复杂模型精检"范式适用于大规模实时流量处理场景。

## 10. 后续问题

- 多应用并发场景下如何实现准确的隧道内应用识别？（DecETT 假设单应用场景）
- Multiplexing 是目前最有效的反检测对策，能否开发新的特征或方法来检测 multiplexed 代理流量？
- 如何在训练数据与测试数据网络环境不一致时保持检测性能？（跨域泛化问题）
- 封装 TLS 握手指纹在 TLS 1.3 普及后是否仍然有效？
- 能否将隧道检测（是否经过隧道）和隧道下的应用识别统一为一个端到端框架？
- 随着 HTTP/3 和 QUIC 的普及，基于 UDP 的隧道（如 QUIC 隧道）是否需要全新的检测范式？
- 流量整形（traffic shaping）能否从根本上消除隧道的统计指纹？其信息论下界是什么？

## 2026-10-21：NestTor 的外层与内层条件分解

[[03-paper-notes/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions|NestTor (TNSM 2026)]] 补充“加密代理中是否承载 Tor”这一目标。其 [[factorized-detection]] 分别学习外层代理与代理域内 Tor，最终 AND。使用完整流的 62 维全局行为和 37 维相对阶段统计；负类校准用独立 Pure Proxy 的 99% 上分位数，不访问目标 ToP 标签。校准收益依代理而变（Table IV 中 Trojan 下降），异质背景固定 AND 的 FPR 为 3.14%，不能用事后乘积分数工作点替代。依据：§IV、Tables IV/VI。

## 2026-10-26 新入库批次（待审核证据）

本节仅追加本批34篇论文的候选关联；不改变既有共识或权重。

| 年份 | 论文 | venue | 笔记 | 关联说明 |
|---:|---|---|---|---|
| 2026 | Tap Dance on Android External Storage: Covert Channels Built on File Operations | INFOCOM | [[03-paper-notes/2026-INFOCOM-Tap_Dance_on_Android_External_Storage__Covert_Channels_Built_on_File_Operations]] | DOI: 10.1109/INFOCOM59046.2026.11571343；摘要/正文候选证据待审核 |
| 2026 | QuicReflo: Exploiting Multi-Flow Redundancy for Restoration-Free Covert Communication Over QUIC | TDSC | [[03-paper-notes/2026-TDSC-QuicReflo__Exploiting_Multi-Flow_Redundancy_for_Restoration-Free_Covert_Communication_Over_QUIC]] | DOI: 10.1109/TDSC.2026.3721648；摘要/正文候选证据待审核 |
| 2026 | TridentDNS: Detecting Diverse DNS Tunnels Via Multidimensional Features | TDSC | [[03-paper-notes/2026-TDSC-TridentDNS__Detecting_Diverse_DNS_Tunnels_Via_Multidimensional_Features]] | DOI: 10.1109/TDSC.2026.3741607；摘要/正文候选证据待审核 |
| 2026 | Feign East, Strike West! Constructing Covert Channel on TLS 1.3 | TIFS | [[03-paper-notes/2026-TIFS-Feign_East_Strike_West_Constructing_Covert_Channel_on_TLS_1.3]] | DOI: 10.1109/TIFS.2026.3725552；摘要/正文候选证据待审核 |
| 2026 | InvisiTunnel: Causality-Preserving Covert Communication over DoH through Request Substitution | TIFS | [[03-paper-notes/2026-TIFS-InvisiTunnel__Causality-Preserving_Covert_Communication_over_DoH_through_Request_Substitution]] | DOI: 10.1109/TIFS.2026.3744608；摘要/正文候选证据待审核 |
| 2026 | Stego-Vector Driven Simultaneous Covert Channels in Streaming Applications | TIFS | [[03-paper-notes/2026-TIFS-Stego-Vector_Driven_Simultaneous_Covert_Channels_in_Streaming_Applications]] | DOI: 10.1109/TIFS.2026.3705932；摘要/正文候选证据待审核 |

## 2026-12-07　新入库论文

- [[03-paper-notes/2026-CCS-PhantomChannel__A_Parasitic_Covert_Channel_via_a_Parsing-Boundary_Blind_Spot_in_BLE_Link-Layer_Traffic|PhantomChannel]]（CCS 2026）。PhantomChannel 的观测差异在事先控制底层发射的受控试验中得到评估，表 1 比较发射端实现，表 2 覆盖五个 BLE 对端。 PDF 第 9 页，§6.1–6.2，Tables 1–2。已核验 `EV-20261207-0711`。
- [[03-paper-notes/2026-CCS-RT-MD__Host-Centric_Real-Time_Detection_of_Multi-Domain_DNS_Data_Exfiltration|RT-MD]]（CCS 2026）。RT-MD 在 GraphTunnel 混合背景、目标 FPR 0.001 的校准条件下，Table 2 报告主机级 TPR 0.9474 与实测 FPR 0.0007。 PDF 第 10 页，§5.3，Table 2。已核验 `EV-20261207-0704`。
- [[03-paper-notes/2026-TIFS-OceanWhisper__A_Covert_Communication_Scheme_for_Time-Varying_Underwater_Acoustic_Channels|OceanWhisper]]（TIFS 2026）。OceanWhisper 在 Table III 的 Rayleigh 仿真消融中报告索引认证使替换检测率由 0.503 增为 1.000，替换评价使用 300 次独立试次。 PDF 第 12 页，§V-A，Table III。已核验 `EV-20261207-0708`。
