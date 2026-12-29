---
type: comparison
name: dataset-comparison-table
created: "2026-05-27"
updated: "2026-12-28"
---

# Dataset Comparison Table

## 数据集对比表

| 数据集 | 任务 | 数据类型 | 规模 | 优点 | 局限 | 相关论文 |
|---|---|---|---|---|---|---|
| ISCX-VPN (2016) | VPN 加密流量分类（应用识别 / 服务分类） | 流量包（PCAP） | Service: 3,694 flows / 60K packets (12类)；App: 2,329 flows / 77K packets (17类) | 领域最早且最广泛使用的 VPN 分类基准；涵盖 VPN 和非 VPN 流量；包含应用和服务两个粒度的标注 | 98.9% 流量为未加密流量（S&P 2025 SoK 指出）；使用已弃用的 3DES、AES-CBC 等旧密码算法；数据量偏小，类别不平衡 | ET-BERT (WWW 2022)；SoK (S&P 2025)；TSCRNN；Deeppacket；[[03-paper-notes/2025-AAAI-Revolutionizing_Encrypted_Traffic_Classification_with_MH-Net__A_Multi-View_Heterogeneous_Graph_Model]]；[[03-paper-notes/2026-arXiv-Where_Do_Flow_Semantics_Reside__A_Protocol-Native_Tabular_Pretraining_Paradigm_for_Encrypted_Traffic_Classification]]；[[03-paper-notes/2026-arXiv-Multimodal_Reasoning_with_LLM_for_Encrypted_Traffic_Interpretation__A_Benchmark]] |
| ISCX-Tor (2016) | Tor 匿名流量分类（应用识别） | 流量包（PCAP） | 3,021 flows / 80K packets (16类) | 唯一广泛使用的 Tor 应用分类公开数据集；覆盖 16 种常见 Tor 应用 | 89.3% 流量为未加密流量（S&P 2025 SoK 指出）；主要使用 AES-CBC 旧密码；规模较小，类别不平衡 | ET-BERT (WWW 2022)；SoK (S&P 2025)；FEC-OSL (TIFS 2026)；[[03-paper-notes/2025-AAAI-Revolutionizing_Encrypted_Traffic_Classification_with_MH-Net__A_Multi-View_Heterogeneous_Graph_Model]]；[[03-paper-notes/2026-arXiv-Multimodal_Reasoning_with_LLM_for_Encrypted_Traffic_Interpretation__A_Benchmark]]；[[03-paper-notes/2026-INFOCOM-Decompose_to_Understand_Fuse_to_Detect__Frequency-Decoupled_Anomaly_Detection_for_Encrypted_Network_Traffic]]；[[03-paper-notes/2026-TIFS-Contextual_Masking_Distillation_for_Network_Traffic_Anomaly_Detection]] |
| USTC-TFC (2016) | 恶意软件加密流量检测 | 流量包（PCAP） | ~9,853 flows / ~97K packets (20类：10恶意+10良性) | 同时包含恶意和良性流量，适合二分类和多分类；覆盖多种恶意软件家族；在恶意软件检测领域广泛使用 | 94.7% 流量为未加密流量（S&P 2025 SoK 指出）；密码算法过时；恶意软件样本来自 2016 年，时效性有限 | ET-BERT (WWW 2022)；SoK (S&P 2025)；FEC-OSL (TIFS 2026)；SmartDetector (TIFS 2025)；[[03-paper-notes/2026-TIFS-Contextual_Masking_Distillation_for_Network_Traffic_Anomaly_Detection]]；[[03-paper-notes/2026-TIFS-LitCVit__A_Lightweight_Self-Supervised_Contrastive_Vision_Transformer_for_Encrypted_Malicious_Traffic_Detection]]；[[03-paper-notes/2026-TIFS-Early-Stage_Detection_of_Encrypted_Malware_Traffic_via_Multi-Flow_Temporal_Graph_Learning]]；[[03-paper-notes/2026-arXiv-Multimodal_Reasoning_with_LLM_for_Encrypted_Traffic_Interpretation__A_Benchmark]] |
| Cross-Platform Application | 跨平台移动应用加密流量识别 | 流量包（PCAP） | iOS: 20,858 flows / 707K packets (196类)；Android: 27,846 flows / 656K packets (215类) | 覆盖 iOS 和 Android 双平台，支持跨平台泛化研究；类别数量大（200+），接近真实场景；在预训练模型研究中被广泛采用 | 69.7% 流量为未加密流量（S&P 2025 SoK 指出）；主要使用 AES-CBC 旧密码；部分类别样本数少，类别不平衡 | ET-BERT (WWW 2022)；SoK (S&P 2025)；FlowPrint (NDSS 2020)；[[03-paper-notes/2026-arXiv-Multimodal_Reasoning_with_LLM_for_Encrypted_Traffic_Interpretation__A_Benchmark]] |
| CSTNET-TLS 1.3 | TLS 1.3 网站加密流量识别 | 流量包（PCAP） | 46,372 flows / 581K packets (120类) | 首个 TLS 1.3 公开数据集；100% 加密流量，无未加密数据泄露问题；使用 AES-GCM 现代密码算法；从 Alexa Top-5000 采集，贴近真实场景 | 类别数量有限（120类）；仅覆盖 TLS 1.3 单一协议；通过 SNI 标注，TLS 1.3 ECH 机制普及后标注方式受限 | ET-BERT (WWW 2022)；SoK (S&P 2025)；MM4flow (CCS 2025)；[[03-paper-notes/2026-arXiv-Multimodal_Reasoning_with_LLM_for_Encrypted_Traffic_Interpretation__A_Benchmark]]；[[03-paper-notes/2026-arXiv-Where_Do_Flow_Semantics_Reside__A_Protocol-Native_Tabular_Pretraining_Paradigm_for_Encrypted_Traffic_Classification]] |
| CipherSpectrum | TLS 1.3 加密流量分类（现代基准） | 流量包（PCAP） | 120,000 sessions (40类 x 3密码套件 x 1,000 sessions) | 100% 加密流量；统一包含 TLS 1.3 三种推荐密码套件（AES-128-GCM, AES-256-GCM, ChaCha20-Poly1305）；类别平衡；由 S&P 2025 SoK 论文提出，旨在替代过时数据集 | 自动化脚本采集，缺乏人工交互，真实性待验证；仅 40 个类别；采集时间为 2024 年初，可能无法反映最新网络变化 | SoK (S&P 2025) |
| CIC-IDS-2017 | 网络入侵检测 / 恶意流量检测 | 流量包（PCAP）+ CSV 特征 | 约 2,800 万条网络连接记录 (7类攻击+正常) | 涵盖多种现代攻击类型（暴力破解、DoS、Web 攻击、渗透等）；提供五天多天采集的真实流量；预处理特征丰富，开箱即用 | 部分攻击流量非加密；数据量大导致训练时间长；存在已知的标签噪声和重复记录问题 | SmartDetector (TIFS 2025)；MetaMRE (Computer Networks 2023)；FEC-OSL (TIFS 2026)；[[03-paper-notes/2026-TIFS-Contextual_Masking_Distillation_for_Network_Traffic_Anomaly_Detection]]；[[03-paper-notes/2026-TMC-FlowXpert__Context-Aware_Flow_Embedding_for_Enhanced_Traffic_Detection_in_IoT_Network]]；[[03-paper-notes/2026-WWW-Proteus__Towards_Accurate_and_Low-overhead_In_Network_Malicious_Traffic_Detection]]；[[03-paper-notes/2026-TDSC-Shattering_Weak_Facades__Trustworthy_Detection_of_Encrypted_Malicious_Traffic_via_Uncertainty-Aware_Fusion]] |
| CIC-DDoS-2019 | DDoS 攻击加密流量检测 | 流量包（PCAP）+ CSV 特征 | 约 5,000 万条网络连接记录 (13类 DDoS 攻击+正常) | 覆盖 13 种最新 DDoS 攻击变体；模拟真实 ISP 网络环境；包含反射型和直接型 DDoS 攻击 | 数据集规模庞大，处理和训练开销高；部分攻击在加密场景下代表性有限；仅聚焦 DDoS 单一攻击类型 | SmartDetector (TIFS 2025)；[[03-paper-notes/2025-NDSS-SketchFeature__High-Quality_Per-Flow_Feature_Extractor_Towards_Security-Aware_Data_Plane]]；[[03-paper-notes/2026-WWW-Proteus__Towards_Accurate_and_Low-overhead_In_Network_Malicious_Traffic_Detection]]；[[03-paper-notes/2026-JCN-A_simulation-based_unified_framework_for_real-time_malicious_traffic_detection_in_multi-environment_networks]] |
| DoHBrw-2020 | DNS-over-HTTPS 流量检测 | 流量包（PCAP） | 约 60 万条 DoH 流量记录 (正常 DoH + 恶意 DoH) | 覆盖新兴的 DoH 加密 DNS 协议；同时包含正常和恶意 DoH 流量；在加密 DNS 分析领域具有独特价值 | 领域相对小众，使用者较少；DoH 协议本身在演化，数据时效性受限；类别较少（二分类为主） | SmartDetector (TIFS 2025) |
| DataCon2021-p2 | 加密隧道下网站流量识别 | 流量包（PCAP） | 4.6 GB (22类) | 聚焦加密隧道场景（通过代理访问网站），具有实际应用价值；所有基于 byte stream 的方法在此数据集上几乎完全失效，凸显 packet length 行为模态的重要性 | 类别数量适中（22类）；数据来源和采集方式公开信息有限；主要在中国网络环境下采集 | MM4flow (CCS 2025) |
| NUDT_MobileTraffic | 移动应用加密流量识别 | 流量包（PCAP） | 707 GB (300类，每类 200 训练样本) | 大规模类别覆盖（300类移动应用）；在 few-shot 场景下具有挑战性；数据量充足 | 数据量极大（707 GB），处理和训练开销高；公开获取途径有限；主要在中国移动网络环境下采集 | MM4flow (CCS 2025) |
| DF95 (Deep Fingerprinting) | Tor 网站指纹攻击（闭世界） | 流量方向序列 | 95 网站 x 1,000 traces = 95,000 traces | 网站指纹攻击领域最广泛使用的基准数据集；数据量充足，支持 10-fold 交叉验证；Alexa Top-100 网站，代表性强 | 闭世界假设过于理想化；仅使用 packet direction，忽略 packet size 和 timing；数据时效性下降（10-14 天后准确率下降） | Deep Fingerprinting (CCS 2018)；Swallow (CCS 2025)；Palette (S&P 2024)；[[03-paper-notes/2025-WSDM-DTPN__A_Diffusion-based_Traffic_Purification_Network_for_Tor_Website_Fingerprinting]]；[[03-paper-notes/2026-TIFS-TrapFlow__Controllable_Website_Fingerprinting_Defense_via_Dynamic_Backdoor_Learning]] |
| Browser | 浏览器流量分类 | 流量包（PCAP） | 7.4 GB (4 类浏览器) | 区分不同浏览器的加密流量特征；在多模态方法研究中有参考价值 | 类别数量极少（仅 4 类）；任务相对简单；公开获取途径有限 | FlowPrint (NDSS 2020)；MM4flow (CCS 2025) |
| CIC-IOT2023 | IoT 加密流量分类与攻击检测 | 流量包（PCAP）+ CSV 特征 | 涵盖 33 种 IoT 设备和多种攻击类型 | 覆盖最新的 IoT 设备和攻击场景；设备种类丰富；包含正常和攻击流量 | IoT 流量模式相对简单，分类难度较低；数据集较新，使用论文尚少 | FG-SAT (TIFS 2025)；[[03-paper-notes/2026-INFOCOM-Decompose_to_Understand_Fuse_to_Detect__Frequency-Decoupled_Anomaly_Detection_for_Encrypted_Network_Traffic]] |
| MAWI (WIDE Backbone) | Tor Bridge 流量检测 | 流量包（PCAP） | 日本 WIDE 骨干网真实流量，Tor 流量占比仅 0.15% | 真实骨干网流量，规模极大；流量比例贴近实际部署场景；长期持续采集 | Tor 流量占比极低（0.15%），类不平衡严重；未直接公开，需申请；仅覆盖日本骨干网 | Tor Bridge Detection (NDSS 2021)；[[03-paper-notes/2025-EuroSys-SuperFE__A_Scalable_and_Flexible_Feature_Extractor_for_ML-based_Traffic_Analysis_Applications]]；[[03-paper-notes/2026-TMC-FlowXpert__Context-Aware_Flow_Embedding_for_Enhanced_Traffic_Detection_in_IoT_Network]]；[[03-paper-notes/2026-arXiv-Where_Do_Flow_Semantics_Reside__A_Protocol-Native_Tabular_Pretraining_Paradigm_for_Encrypted_Traffic_Classification]] |
| UCDA18 | 加密流量分类 | 流量包（PCAP） | 加密流量分类基准数据集 | 加密流量分类早期常用数据集之一；涵盖多种加密应用 | 数据量有限；类别数量较少；时效性受限 | FlowPic (INFOCOM 2019) |
| CHNAPP | 移动应用加密流量分类 | 流量包（PCAP） | 中国移动应用流量数据集 | 覆盖中国本土移动应用场景；贴近国内实际网络环境 | 公开获取途径有限；主要在中国网络环境下采集；国际研究使用较少 | FlowPic (INFOCOM 2019) |
| NORMAL_TOR + DAPP variants | 网站指纹攻击（DApp + Reload） | 流量方向序列 | 5 个场景数据集：普通网站 Tor 访问、DApp Chrome/Tor 访问、普通网站/DApp Reload | 首次涵盖 DApp 流量和 reload traffic 的 WF 数据集；4/5 个数据集无公开替代品；使用最新版 Tor Browser 采集 | 数据集规模未详细公开；仅涵盖有限数量的网站/DApp；采集环境特定 | Exploring Uncharted Waters (TIFS 2023) |
| OSTrain / OSValidate / OSTest | Tor 洋葱服务流量关联 | 流量包（PCAP）+ 元数据 | 3 个划分集（训练/验证/测试），涵盖 14 个地理位置的洋葱服务会话 | 涵盖 clearnet 和 onion service 网站；14 个全球地理位置部署；遵循 Tor 研究安全委员会建议；代码和数据集公开 | 数据采集需控制 Tor 节点；实验环境特定；仅覆盖特定时间段的流量 | SUMo Flow Correlation (NDSS 2024) |
| DataCon2020 | 加密恶意流量检测 | 流量包（PCAP） | 加密恶意流量检测竞赛数据集 | 聚焦加密恶意流量检测的实战场景；竞赛背景保证数据质量和标注可靠性 | 类别信息有限；数据来源和采集方式公开信息有限；主要在中国网络环境下采集 | Session-Transformer (JIoT 2025)；[[03-paper-notes/2026-TIFS-Contextual_Masking_Distillation_for_Network_Traffic_Anomaly_Detection]] |
| CIC-AndMal-2017 | Android 恶意软件加密流量检测 | 流量包（PCAP）+ CSV 特征 | 多种 Android 恶意软件家族的网络流量 | 覆盖多种 Android 恶意软件家族；在恶意软件检测领域广泛使用；提供丰富的流量特征 | 仅覆盖 Android 平台；恶意软件样本时效性有限；部分流量非加密 | MIETT (AAAI 2025)；Session-Transformer (JIoT 2025)；Multi-ARCL (JPDC 2025)；ASNet (TIFS 2025) |
| MIRAGE2019 | 移动应用加密流量分类 | 流量包（PCAP） | 移动应用流量基准数据集 | 聚焦移动应用场景；在预训练模型评估中被采用 | 公开获取途径需确认；研究使用论文相对较少 | TraGe (IWQoS 2025) |
| NJUPT2023 | 加密流量分类（持续学习） | 流量包（PCAP） | 南京邮电大学采集的移动应用流量数据集 | 涵盖中国本土应用场景；在持续学习场景下具有挑战性；包含应用上/下架变化 | 采集环境特定（中国校园网）；公开获取途径有限；国际研究使用较少 | Multi-ARCL (JPDC 2025) |
| DoHBrw-2020 | DNS-over-HTTPS 流量检测 | 流量包（PCAP） | 约 60 万条 DoH 流量记录 (正常 DoH + 恶意 DoH) | 覆盖新兴的 DoH 加密 DNS 协议；同时包含正常和恶意 DoH 流量；在加密 DNS 分析领域具有独特价值 | 领域相对小众，使用者较少；DoH 协议本身在演化，数据时效性受限；类别较少（二分类为主） | TrafficGPT (arXiv 2024)；SmartDetector (TIFS 2025)；[[03-paper-notes/2026-INFOCOM-Decompose_to_Understand_Fuse_to_Detect__Frequency-Decoupled_Anomaly_Detection_for_Encrypted_Network_Traffic]]；[[03-paper-notes/2026-TDSC-Shattering_Weak_Facades__Trustworthy_Detection_of_Encrypted_Malicious_Traffic_via_Uncertainty-Aware_Fusion]] |
| ISP Dataset (Merit Network) | VPN 流量指纹检测 | 流量包（PCAP） | 美国 Merit Network ISP 镜像流量，日均 15TB、20亿流 | 百万用户级真实 ISP 流量；涵盖真实 VPN 和混淆 VPN 连接；规模极大 | 非公开数据集，需与 ISP 合作；仅覆盖特定 ISP 用户群；VPN 标注需额外验证 | OpenVPN Fingerprinting (USENIX 2024) |
| ZMap Set | VPN 流量指纹检测（互联网扫描） | 流量包/元数据 | 通过 ZMap 扫描获取的全球 VPN 服务器响应数据 | 覆盖全球范围 VPN 服务器；大规模互联网扫描数据 | 非传统流量数据集；仅包含服务器响应；需结合其他数据使用 | OpenVPN Fingerprinting (USENIX 2024) |
| Censys Set | VPN 流量指纹检测（互联网扫描） | 流量包/元数据 | 通过 Censys 扫描获取的 VPN 服务元数据 | 覆盖全球范围 VPN 服务；提供丰富的服务端元数据 | 非传统流量数据集；仅包含服务端信息；需结合其他数据使用 | OpenVPN Fingerprinting (USENIX 2024) |
| CW_500 (STAR) | 网站指纹攻击（闭世界） | 流量方向序列 | 500 网站，每网站多条 trace | STAR 论文构建的大规模闭世界 WF 数据集；覆盖 500 个网站；支持零样本/少样本 WF 评估 | 闭世界假设过于理想化；与 STAR 方法耦合，独立使用需确认 | STAR (INFOCOM 2026) |
| IW_2000 (STAR) | 网站指纹攻击（增世界） | 流量方向序列 | 2,000 网站，含已见和未见网站 | STAR 论文构建的增世界 WF 数据集；支持评估模型对未见网站的泛化能力 | 数据集与 STAR 方法耦合；规模和采集细节需参考原论文 | STAR (INFOCOM 2026) |
| OW_top500 (STAR) | 网站指纹攻击（开世界） | 流量方向序列 | top-500 监控网站 + 百万级干扰网站 | STAR 论文构建的开世界 WF 数据集；模拟真实场景（百万级干扰网站中识别目标）；评估 AUC 和精确率-召回率 | 数据集与 STAR 方法耦合；开世界设置的负样本比例需参考原论文 | STAR (INFOCOM 2026) |
| HTPA（HTPA-RD / HTPA-TS-n / Pos-n） | 混淆 HTTPS 隧道流量检测（二分类） | 流量包（PCAP） | 1,325,844 条流（隧道 171,143 + 正常 1,154,701；623 隧道主机 / 1,356 隧道服务 + 3,648 正常主机 / 3,711 正常服务）；HTPA-RD / HTPA-TS-n / Pos-n 为填充与整形混淆变体 | 目前最大的 HTTPS 隧道数据集；开源；HTPA-RD / HTPA-TS-n / Pos-n 提供填充（padding）与整形（shaping）混淆评估体系；不依赖包序列与载荷 | 受控环境采集（企业网络 + 5 名志愿者标注）；混淆变体为离线改造生成，与真实自适应混淆工具有差距；模型代码未开源 | [[03-paper-notes/2025-JCN-Enhanced_detection_of_obfuscated_HTTPS_tunnel_traffic_using_heterogeneous_information_network]] |
| Pre-Conflux / Post-Conflux | Tor 网站指纹攻击（开放世界） | Tor cell 序列（方向/时序元数据） | 800,000+ traces；Pre-Conflux：103 监控网页 / 103,369 监控 + 79,833 非监控；Post-Conflux：112 网页 / 530,257 监控 + 31,724 非监控 | 首个 guard 节点视角采集的真实 Tor 开放世界数据集；非监控流量为真实 Tor 用户流量；支持 Conflux 流量分割评估；开源（OSF） | 监控流量为合成采集；仅 guard 视角；监控网页取自 Tranco 10,000 之外；Conflux 仅评估默认 LowRTT 调度 | [[03-paper-notes/2026-arXiv-Reality_Check_for_Tor_Website_Fingerprinting_in_the_Open_World]] |
| FPD / SCD / MCD（QCSD HTTP/3-QUIC） | 网站指纹攻击 / 防御评估（HTTP/3-QUIC 场景） | 流量包（PCAP，QUIC） | 共 52,000 监控样本（FPD 20,000、SCD 20,000、MCD 12,000；100 监控网站）+ 22,000 未监控样本 | 真实 HTTP/3-QUIC 网页浏览数据集；覆盖全页浏览 / 单连接 / 多连接三种采集模式；WF 防御与 QUIC 场景评估的重要基准 | 2021-07 采集，网站漂移影响时效性；仅覆盖 HTTP/3-QUIC，跨协议泛化未覆盖 | [[03-paper-notes/2025-TIFS-WF-A2D_Enhancing_Privacy_With_Asymmetric_Adversarial_Defense_Against_Website_Fingerprinting]] |
| Rimmer | Tor 网站指纹攻击（闭世界） | 流量方向序列 | 877 类 × 2,000 样本 | 类别数多（877 类）、样本量大；深度学习方法常用评估基准 | 数据时效性有限；闭世界假设过于理想化 | [[03-paper-notes/2026-TIFS-TrapFlow__Controllable_Website_Fingerprinting_Defense_via_Dynamic_Backdoor_Learning]] |
| DS-19 | Tor 网站指纹攻击（闭世界 + 开世界） | 流量方向序列 | 100 监控类 × 100 样本 + 10,000 未监控 | 经典 WF 数据集之一；包含未监控类，支持开放世界评估 | 每类仅 100 样本，规模有限 | [[03-paper-notes/2026-TIFS-TrapFlow__Controllable_Website_Fingerprinting_Defense_via_Dynamic_Backdoor_Learning]] |
| TrapFlow 自采 Tranco Top-100 Tor 数据集 | 网站指纹防御（真实 Tor 部署验证） | Tor 流量轨迹 | Tranco Top-100 网站 × 100 轨迹/防御，每轨迹独立 Tor 电路 | 真实 Tor 网络环境（出口节点）采集；用于后门式 WF 防御的原型验证 | 规模有限；与 TrapFlow 部署框架耦合 | [[03-paper-notes/2026-TIFS-TrapFlow__Controllable_Website_Fingerprinting_Defense_via_Dynamic_Backdoor_Learning]] |
| Beyond Single Tabs 自采多标签页数据集 | 多标签页网站指纹攻击（少样本） | 流量方向序列（多标签页混合流量） | Tor：100 网站 × 100 traces；Edge：100 × 50；Chrome：100 × 50 | 面向多标签页少样本 WF 的数据集；覆盖 Tor / Edge / Chrome 三种浏览器；代码开源 | 每类样本量有限；采集环境特定；防御场景未验证 | [[03-paper-notes/2025-WWW-Beyond_Single_Tabs__A_Transformative_Few-Shot_Approach_to_Multi-Tab_Website_Fingerprinting_Attacks]] |
| ARES open-world（Tor） | 网站指纹攻击（开放世界 / 多标签页） | 流量方向序列 | ARES (S&P 2023) 发布的 Tor open-world 数据集 | 开放世界多标签页 WF 公开基准；被少样本多标签页研究采用 | 与 ARES 方法耦合；具体规模需参考原论文 | [[03-paper-notes/2025-WWW-Beyond_Single_Tabs__A_Transformative_Few-Shot_Approach_to_Multi-Tab_Website_Fingerprinting_Attacks]] |
| HOLMES&WATSON 自采 HTTPS 数据集 | HTTPS 网站指纹攻击（闭世界 + 开世界） | 流量包（PCAP，HTTPS 元数据） | 1.5TB+；220,000 样本；80,000 网站；12 个实验场景（2024-07~09，10 台 AWS 服务器采集） | 首个含困难网络条件 / 多浏览器 / 现实监控集的 HTTPS WF 数据集；规模大、场景全；开源 | 仅单浏览器环境可用；2024 年采集，网站漂移影响时效性；特征依赖 HTTP 版本并行性 | [[03-paper-notes/2025-WWW-HOLMES&WATSON__A_Robust_and_Lightweight_HTTPS_Website_Fingerprinting_through_HTTP_Version_Parallelism]] |
| M-En（IoT23 + CICDDoS2019 融合） | 多环境网络恶意流量检测（二分类） | 流量特征（PLS canonical 融合特征） | IoT23 与 CICDDoS2019 各取 5 万样本融合，共 10 万（15 特征）；另有真实 M-En 数据集（80k 训练 / 20k 测试） | 首个统一 IoT 与传统 IP 流量的多环境数据集；PLS canonical 显式建模跨数据集相关性；数据与代码开源 | 融合数据为仿真生成而非真实采集；实时准确率（0.71）显著低于离线（0.98）；统计显著性弱 | [[03-paper-notes/2026-JCN-A_simulation-based_unified_framework_for_real-time_malicious_traffic_detection_in_multi-environment_networks]] |
| Bright Data EarnApp 数据集 | 住宅代理（RESIP）流量检测 | 流量包（PCAP） | 15 个月（2024-04~2025-07）；696 个两小时 PCAP，约 900GB；D_E 6,315,551 条连接 + D_S（10,000 直连 + 1,643 中继） | 全球最大 RESIP 网络（EarnApp）的大规模真实流量；背景与代理流量同环境共采；含对抗攻击鲁棒性评估 | 仅覆盖 Bright Data 一家提供商；背景流量为模拟器合成；数据集未公开 | [[03-paper-notes/2026-NDSS-Beyond_RTT__An_Adversarially_Robust_Two-Tiered_Approach_for_Residential_Proxy_Detection]] |
| ResAware 自采跨环境数据集 | 网站指纹攻击（跨环境鲁棒性） | 加密流量 + 应用层资源配对数据 | 160,000+ 配对样本；5 个月跨度；6 个全球节点（US/JP/SG/ZA/AU/DE）；100 监控网站 + 83,645 非监控；含时间 / 地理 / 代理 / 浏览器四类漂移子集 | 首个训练-推理跨环境配对 WF 数据集；覆盖时间 / 地理 / 代理 / 浏览器漂移场景；开源 | 资源级信息需 TLS 密钥日志（训练时特权信息）；未覆盖 Tor 场景 | [[03-paper-notes/2026-arXiv-ResAware__Cross-Environment_Website_Fingerprinting_via_Resource-Privileged_Distillation]] |
| CICIoT2022 | IoT 流量分类 / 恶意流量检测 | 流量包（PCAP） | CIC IoT 2022 真实世界数据集（Dadkhah et al. 2022） | 大规模真实 IoT 多设备流量画像；覆盖多种 IoT 攻击 | 具体规模需参考原论文；IoT 流量模式相对简单 | [[03-paper-notes/2025-AAAI-Revolutionizing_Encrypted_Traffic_Classification_with_MH-Net__A_Multi-View_Heterogeneous_Graph_Model]]；[[03-paper-notes/2026-TIFS-LitCVit__A_Lightweight_Self-Supervised_Contrastive_Vision_Transformer_for_Encrypted_Malicious_Traffic_Detection]] |
| 5GAD-2022 | 5G 网络攻击检测 | 流量包（PCAP） | 5G 攻击检测数据集（2022） | 覆盖 5G 网络攻击场景；用于预训练模型跨域泛化评估 | 具体规模需参考原论文；5G 场景相对小众 | [[03-paper-notes/2026-TIFS-LitCVit__A_Lightweight_Self-Supervised_Contrastive_Vision_Transformer_for_Encrypted_Malicious_Traffic_Detection]] |
| MCFP | 加密恶意流量检测 | 流量包（PCAP） | 恶意加密流量数据集 | 加密恶意流量公开数据集；跨域泛化评估用 | 具体规模需参考原论文 | [[03-paper-notes/2026-TIFS-LitCVit__A_Lightweight_Self-Supervised_Contrastive_Vision_Transformer_for_Encrypted_Malicious_Traffic_Detection]] |
| TII-SSRC-23 | IoT 恶意流量检测 | 流量包（PCAP） | TII 网络安全研究挑战赛（SSRC）2023 数据集 | 工业界来源的 IoT 恶意流量数据；支持跨域泛化评估 | 具体规模需参考原论文 | [[03-paper-notes/2026-TIFS-LitCVit__A_Lightweight_Self-Supervised_Contrastive_Vision_Transformer_for_Encrypted_Malicious_Traffic_Detection]] |
| IoT-23（Stratosphere） | IoT 恶意流量 / 僵尸网络检测 | 流量包（PCAP） | IoT-23 数据集（20 个恶意软件捕获 + 3 个良性 IoT 捕获） | IoT 僵尸网络恶意流量公开基准；恶意与良性混合 | 以 IoT 设备流量为主；恶意样本采集较早；标注粒度需确认 | [[03-paper-notes/2026-TIFS-LitCVit__A_Lightweight_Self-Supervised_Contrastive_Vision_Transformer_for_Encrypted_Malicious_Traffic_Detection]]；[[03-paper-notes/2026-JCN-A_simulation-based_unified_framework_for_real-time_malicious_traffic_detection_in_multi-environment_networks]] |
| CTU-Malware | 加密恶意流量早期检测 | 流量包（PCAP） | CTU-Malware 捕获（D1 六家族 + D2 未见恶意软件），配合 USTC-TFC2016 划分 D3/D4 | 多家族恶意软件真实捕获；支持早期检测（20% 流量）与零样本评估；论文声称开源 | 未见恶意软件实验与 D1 同源（非跨数据集）；开源 URL 未给出 | [[03-paper-notes/2026-TIFS-Early-Stage_Detection_of_Encrypted_Malware_Traffic_via_Multi-Flow_Temporal_Graph_Learning]] |
| TON-IoT | IoT / IIoT 恶意流量与攻击检测 | 流量包（PCAP）+ CSV 特征 | TON_IoT 数据集（IoT/IIoT 多源真实数据） | 覆盖 IoT/IIoT、云与网络多源攻击场景；图学习方法常用基准 | 具体规模需参考原论文；数据采集环境特定 | [[03-paper-notes/2026-TDSC-Shattering_Weak_Facades__Trustworthy_Detection_of_Encrypted_Malicious_Traffic_via_Uncertainty-Aware_Fusion]] |
| UNSW-NB15 | 网络入侵检测 / 恶意流量检测 | 流量包（PCAP）+ CSV 特征 | 约 250 万条记录（9 类攻击 + 正常） | 覆盖现代攻击类型（Fuzzers、Backdoors、DoS、Exploits 等）；入侵检测领域广泛使用 | 部分攻击流量非加密；2015 年采集，时效性有限；类别不平衡 | [[03-paper-notes/2026-TMC-FlowXpert__Context-Aware_Flow_Embedding_for_Enhanced_Traffic_Detection_in_IoT_Network]]；[[03-paper-notes/2026-WWW-Proteus__Towards_Accurate_and_Low-overhead_In_Network_Malicious_Traffic_Detection]] |
| CAIDA | 良性背景流量 / 数据平面特征提取评估 | 流量包（PCAP，匿名化骨干网流量） | CAIDA 匿名化互联网迹（实验中用 5 秒迹） | 真实骨干网流量，规模大；作为良性背景广泛使用 | 无标注；仅覆盖美国骨干网；公开需申请 | [[03-paper-notes/2025-NDSS-SketchFeature__High-Quality_Per-Flow_Feature_Extractor_Towards_Security-Aware_Data_Plane]] |
| N-BaIoT | IoT 僵尸网络检测 | 流量统计特征 | N-BaIoT 数据集（Mirai / Bashlite 攻击，9 种 IoT 设备） | IoT 僵尸网络检测公开基准；覆盖多种 IoT 设备 | 仅覆盖两种僵尸网络家族；采集时间较早 | [[03-paper-notes/2025-EuroSys-SuperFE__A_Scalable_and_Flexible_Feature_Extractor_for_ML-based_Traffic_Analysis_Applications]] |
| Kitsune | 网络入侵检测（特征提取评估） | 流量包（PCAP） | Kitsune 数据集（9 种攻击场景，视频监控 IoT 环境） | 覆盖多种攻击类型（ARP 欺骗、DoS、僵尸网络等）；入侵检测常用基准 | 具体规模需参考原论文；与 Kitsune 方法耦合 | [[03-paper-notes/2025-EuroSys-SuperFE__A_Scalable_and_Flexible_Feature_Extractor_for_ML-based_Traffic_Analysis_Applications]] |
| HomeMole | IoT 设备指纹识别 | 流量包（PCAP） | HomeMole 数据集（7 类 IoT 设备） | IoT 设备指纹公开数据集；支持流量混淆防御评估 | 类别较少（7 类）；设备种类有限 | [[03-paper-notes/2026-USENIX-Defending_against_Traffic_Analysis_Attacks_with_Flexible_In-Network_Obfuscation]] |
| CW100 | Tor 网站指纹攻击（闭世界） | 流量方向序列 | 100 网站（DTPN 中每类 2,425 条流） | WF 领域常用 100 网站数据集；支持防御与攻击评估 | 规模较 DF95 小；采集环境特定 | [[03-paper-notes/2025-WSDM-DTPN__A_Diffusion-based_Traffic_Purification_Network_for_Tor_Website_Fingerprinting]]；[[03-paper-notes/2026-USENIX-Defending_against_Traffic_Analysis_Attacks_with_Flexible_In-Network_Obfuscation]] |
| QuicCourier 自采 QUIC 数据集 | QUIC 隐蔽信道检测（对抗评估） | 流量包（PCAP，QUIC 包游程序列） | 5 网站（ACM/CGsociety/Facebook/Pinterest/Xhs）各约 6,000 条流（共约 3 万）+ 11,000 条 Alexa Top 背景 QUIC 样本 | 真实 QUIC 网页浏览数据；面向隐蔽信道检测的对抗评估 | 网站数量少（5 个）；数据集未公开 | [[03-paper-notes/2025-TDSC-QuicCourier__Leveraging_the_Dynamics_of_QUIC-_Based_Website_Browsing_Behaviors_Through_Proxy_for_Covert_Communication]] |
| GTT23 | 网站指纹攻击（真实 Tor 踪迹测量） | Tor 流量轨迹（8 台出口中继被动测量） | 13,900,621 条电路 / 1,142,115 个域名 / 68 个端口（2023 年 13 周测量；受控发布，验证过的研究者按需申请） | 首个真实 Tor 出口侧踪迹数据集，规模达千万级电路；可用于揭示合成 WF 数据集的系统性失真；受控发布兼顾研究伦理 | 受控发布需按需申请而非直接下载；仅出口侧被动观测，无客户端侧信息；使用受 Tor 研究伦理约束 | GTT23 (PAM 2026)；[[03-paper-notes/2026-PAM-A_Measurement_of_Genuine_Tor_Traces_for_Realistic_Website_Fingerprinting]]；[[03-paper-notes/2026-arXiv-Chameleon__Robust_Defense_Against_Tor_Website_Fingerprinting_via_Many-to-Many_Traffic_Morphing]] |
| DoE measurement dataset (resolver feature/latency records + webpage-load metrics) | 加密 DNS（DoQ vs DoH/3）大规模对比测量 | 测量记录（resolver 特征/时延记录 + 网页加载指标） | 3,000+ DoE resolvers / 70+ 国家；每协议探测 719,281 个网站；1,869,105 次成功页面加载；46,440 域名最终对比集 | 覆盖 DoQ 与 DoH/3 两协议的全球 resolver 与网页加载对照；跨 70+ 国家、百万级网站实验；公开于 Zenodo（10.5281/zenodo.17860118） | 仅覆盖两种加密 DNS 协议，未含 DoT；resolver 国家分布偏斜未说明；需自行按 Zenodo 记录重建分析管线 | DNS Privacy (PAM 2026)；[[03-paper-notes/2026-PAM-The_Future_of_DNS_Privacy__A_Comparison_of_DNS_over_QUIC_and_DNS_over_HTTP3]] |
| IoTrace | IoT 无线流量指纹防御评估 | 流量包（PCAP，WiFi 空口） | 22 台设备的 2 个月空闲流量 + 53 类行为流量（自建 WiFi testbed，随源码一同发布） | 同时覆盖长时间空闲画像与 53 类细粒度行为；随 AirMask 源码一同公开；支持无线指纹攻击/防御评估 | 设备仅 22 台，种类覆盖有限；自建 testbed 环境特定；仅 WiFi 场景，不含其他无线制式 | AirMask (TDSC 2026)；[[03-paper-notes/2026-TDSC-AirMask__Enabling_Air-to-Air_Masking_of_Wireless_Traffic_Fingerprints_in_WiFi-Based_IoT_Environments]] |
| 自采集真实多标签页 WF 数据集（Tor） | 多标签页网站指纹攻击（少样本） | Tor 流量轨迹（多标签页混合流量） | 50 网站 × {3,4,5} tab × 20,000 组合 × 3 次访问 + 每站 30 次单标签页访问；扩展 25 网站 × 25 组合 × 20 次访问；约 2 个月、新加坡节点 | 首个含"对齐单标签页访问"的真实多标签页 WF 数据集，支持 support 引导的少样本评测；含约 2 个月窗口的时间漂移；论文声明随 artifact 一并发布 | 采集地为单一节点（新加坡），地理泛化受限；标签页组合为枚举式而非自然浏览行为；真实网络条件下所有方法 P@k 下降超 20% | MMF (USENIX Security 2026)；[[03-paper-notes/2026-USENIX-Towards_Practical_Few-shot_Multi-tab_Website_Fingerprinting]] |
| Synthetic encrypted-traffic dataset (CICIDS2017 + darknet based) | 加密流量分类（合成数据生成） | 合成流量（流量级特征记录） | 734,550 条合成流记录（由 367,275 条真实记录生成）；7 个流级特征；正常/异常类别平衡；正常 5 簇 / 异常 3 簇结构 | 用 Isolation Forest 伪标签 + K-means 类内聚类 + 相关性感知采样生成，质量分 88.2%；类别平衡且簇结构明确；随论文 GitHub 仓库公开 | 为流量级特征记录而非原始 PCAP，不能用于字节级/包序列表示方法；来源限于 CICIDS2017 + darknet，协议与年代覆盖有限；合成数据训练的增益需独立验证 | Generative AI for Encrypted Traffic Analysis (arXiv 2026)；[[03-paper-notes/2026-arXiv-Generative_AI_for_Encrypted_Traffic_Analysis__Synthetic_Dataset_Generation_and_Classifier_Evaluation]] |
| PA3 proxied website traffic dataset | 网站指纹攻击（代理诱导漂移） | 流量包（PCAP，含密钥材料） | 约 1 TB；80 网站 × 4 协议（NoProxy/VMess/Shadowsocks/Trojan）；商业代理服务采集，3 台客户端（中国高校校园网 ×2、美国商业云 VM ×1） | 首个覆盖多代理协议的 WF 漂移数据集，含加密前后配对所需的密钥材料；规模达 TB 级；随 PA3 仓库公开 | 仅 80 个网站，类别数有限；客户端地理集中（主要中国校园网 + 1 台美国 VM）；代理服务器分布仅日本/新加坡/美国；覆盖协议仅 3 种代理 | PA3 (arXiv 2026)；[[03-paper-notes/2026-arXiv-Mitigating_Proxy-Induced_Traffic_Drift_in_Website_Fingerprinting_via_Model-Agnostic_Traffic_Tailoring]] |
| Firefox 132-141 BIH dataset | 代理协议流大小（BIH）稳定性纵向分析 | 流量包（PCAP，代理协议流量） | Firefox 132（2024-10 发布）至 141（2025-07 发布）共 10 个版本逐版本采集 | 唯一逐浏览器版本采集的代理协议流量集合，支持 BIH 流大小随版本稳定性的纵向分析；随 PA3 仓库发布 | 仅覆盖 Firefox 单浏览器；仅服务于 BIH 稳定性分析这一特定用途；未覆盖其他客户端平台 | PA3 (arXiv 2026)；[[03-paper-notes/2026-arXiv-Mitigating_Proxy-Induced_Traffic_Drift_in_Website_Fingerprinting_via_Model-Agnostic_Traffic_Tailoring]] |
| Paired corpus（配对语料，同一次浏览同时记录带/不带 SNI 的连接） | 流量标签溯源审计（SNI 信息量诊断） | 流量包（PCAP，配对连接） | 888 次 Chromium 运行 / 31 个目标 / 85,732 条连接；其中 21,387（24.95%）自带 SNI | 同一次浏览同时记录带/不带 SNI 的连接，可直接量化 SNI 侧信道的信息量与过滤代价；支撑可证伪的标签溯源诊断 | 单一浏览器（Chromium）、单一网络观测点、固定站点清单，作者明确称只确立机制而非普适常数；目标数有限（31 个） | SoK Flow Labels (arXiv 2026)；[[03-paper-notes/2026-arXiv-SoK__Where_Do_Flow_Labels_Come_From__Auditing_Label_Provenance_in_Encrypted_Traffic_Benchmarks]] |
| NestTor Benchmark | ToP / Non-ToP；四类语义保留 | 双向 TCP 流/PCAP 与行为特征 | 349,891 流、1,663 域名、四代理、2025-01 至 2026-07 | Pure Proxy 与 Direct Tor 困难负类；域名/capture 隔离；确认 2,300、later 23,374 | 公开 650 流 compatibility 样例不含 Pure Proxy，不是完整开发/确认集；全量访问需另核对 | [[03-paper-notes/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions\|NestTor (TNSM 2026)]]，§V-A、Appendix D |

## 数据集使用频率统计

基于扫描的论文笔记，各数据集在论文中被引用的频率如下：

| 数据集 | 引用次数 | 主要使用场景 |
|---|---|---|
| ISCX-VPN (2016) | 高 | VPN 分类、加密流量分类通用基准 |
| USTC-TFC (2016) | 高 | 恶意软件流量检测基准 |
| ISCX-Tor (2016) | 中 | Tor 流量分类 |
| Cross-Platform Application | 中 | 跨平台应用识别、预训练模型评估 |
| CSTNET-TLS 1.3 | 中 | TLS 1.3 流量分类、预训练模型评估 |
| CIC-IDS-2017 | 中 | 入侵检测、恶意流量检测 |
| CipherSpectrum | 低（新） | TLS 1.3 现代加密基准（替代过时数据集） |
| DF95 | 高（WF领域） | 网站指纹攻击/防御评估 |

## 关键发现

1. **过时数据集问题**：S&P 2025 SoK 论文实证揭示，ISCX-VPN、ISCX-Tor、USTC-TFC 等广泛使用的数据集包含大量未加密流量（89.3%--98.9%），且使用已弃用的密码算法（3DES、RC4、AES-CBC），可能导致分类器性能虚高。

2. **现代加密数据集稀缺**：仅有 CipherSpectrum 和 CSTNET-TLS 1.3 两个数据集完全使用 TLS 1.3 现代密码套件，且均为 100% 加密流量。

3. **领域碎片化**：不同研究方向（WF、恶意软件检测、应用分类、入侵检测）使用不同数据集，缺乏统一的跨任务基准。

4. **数据集规模趋势**：从 GB 级（ISCX 系列）到 TB 级（MM4flow 预训练数据），预训练范式推动了数据规模的大幅增长。

### 2026-09-29 增量证据
- Forge、HiFi-WF、RoFiRe、TraVerse均指向多标签、子页面、真实Tor或动态条件；当前笔记仅记录论文声明，未将数据规模和切分规则写入可比数值列。

## 2026-10-26 新入库数据集审计（待审核）

本批论文摘要/解析文本中出现的 ISCX、QUIC、CIC-IDS2017、CIC-DoHBrw、UNSW-NB15 等均为已有数据集或协议名；尚未确认有需要新建条目的公共数据集。ARI-LLM、MonPlan、协议模糊测试和多篇隐蔽信道论文的实验数据来源需回看正文后再决定是否新增。

| 论文 | 解析到的候选数据集/协议 | 状态 |
|---|---|---|
| ARI-LLM: Autoregressive Imputation for Network Traffic Matrix via Large Language Models | 摘要未明确说明 | pending_review |
| Automated Construction of High-Quality Initial Seed Corpus for Network Protocol Fuzzing | 摘要未明确说明 | pending_review |
| HF-Transformer: A Non-Pretrained Encrypted Network Traffic Classification Model Based on Packet Header Fields | 摘要未明确说明 | pending_review |
| MonPlan: Taming Network Measurement with Accurate and Resource-Efficient Sketch-INT Co-Design | 摘要未明确说明 | pending_review |
| PP-OpenNet: Privacy-Preserved Open Set Classification for Network Traffic | 摘要未明确说明 | pending_review |
| PacketLoom: A Unified Preprocessing Framework for Multi-Modal Network Traffic Analysis | 摘要未明确说明 | pending_review |
| Practical VPN Fingerprinting using Coarse Inference of Field Specifications in Data Channels | 摘要未明确说明 | pending_review |
| Synecdoche: Efficient and Accurate In-Network Traffic Classification via Direct Packet Sequential Pattern Matching | 摘要未明确说明 | pending_review |
| Tap Dance on Android External Storage: Covert Channels Built on File Operations | 摘要未明确说明 | pending_review |
| A Unified Oversampling-Based Imbalance Processing Framework for Network Traffic Anomaly Detection | 摘要未明确说明 | pending_review |
| Behavioral Evidence-Based Hierarchical Decision Refinement for Encrypted Malicious Traffic Classification in Decentralized Data Circulation | 摘要未明确说明 | pending_review |
| Drift-Aware Adaptive Website Fingerprinting | 摘要未明确说明 | pending_review |
| Fooling Multi-Tab Browsing: Few-Shot Website Fingerprinting Attacks and Lightweight Obfuscation Defenses | 摘要未明确说明 | pending_review |
| GenETC: Dynamic Graph-enhanced Fine-tuning for Encrypted Traffic Classification | 摘要未明确说明 | pending_review |
| Generating Adversarial Network Traffic via Multi-Model Guided Adversarial Diffusion | 摘要未明确说明 | pending_review |
| Is the Data Really Noisy? Rethinking Traffic Filtering for Encrypted Traffic Classification | 摘要未明确说明 | pending_review |
| QuicReflo: Exploiting Multi-Flow Redundancy for Restoration-Free Covert Communication Over QUIC | 摘要未明确说明 | pending_review |
| RearView: Secure Two-Stage Malicious Traffic Identification with Dynamic Relationship Awareness | 摘要未明确说明 | pending_review |
| TridentDNS: Detecting Diverse DNS Tunnels Via Multidimensional Features | 摘要未明确说明 | pending_review |
| DualGuard: An Adaptive Detection Framework for Concurrent Malicious and Normality Drifts in Network Traffic | 摘要未明确说明 | pending_review |
| Feign East, Strike West! Constructing Covert Channel on TLS 1.3 | 摘要未明确说明 | pending_review |
| InvisiTunnel: Causality-Preserving Covert Communication over DoH through Request Substitution | 摘要未明确说明 | pending_review |
| Stego-Vector Driven Simultaneous Covert Channels in Streaming Applications | 摘要未明确说明 | pending_review |
| Two Heads Are Better Than One: Models-to-Model Learning for Encrypted Traffic Analysis | 摘要未明确说明 | pending_review |
| Two Heads Are Not Better Than One: Continual Learning From Multiple Models for Encrypted Traffic Analysis | 摘要未明确说明 | pending_review |
| Avatar: Securing Anonymous Communication With Relay Anonymity | 摘要未明确说明 | pending_review |
| Enabling Entangled Cache Probing for Remotely Reconstructing DNS Query Dynamics | 摘要未明确说明 | pending_review |
| Encrypted Network Traffic Classification Using Generative and Contrastive Self-Supervised Learning | 摘要未明确说明 | pending_review |
| Fighting the Enemy Within: Traffic Semantics-Driven Framework Against Noisy Labels for Robust Traffic Classification | 摘要未明确说明 | pending_review |
| KAN-Vis: Efficient and Lightweight Visual Technique for Network Traffic Classification Using Kolmogorov–Arnold Network | 摘要未明确说明 | pending_review |
| Making the Best of Both Worlds: Universal Perturbations for Live Black-Box Evasion Against NIDS in Encrypted Traffic | 摘要未明确说明 | pending_review |
| QDCR: DNS–QUIC Cross-Protocol Traffic Amplification for Denial-of-Service Attacks | 摘要未明确说明 | pending_review |
| SRViT: A Robust Online Encrypted Traffic Classification Based on Vision Transformer | 摘要未明确说明 | pending_review |
| When Pre-Training Meets Contrast Learning: Few-Shot Encrypted Traffic Classification With Novelty Detection | 摘要未明确说明 | pending_review |

## 2026-11-17　2026-COSINT-北邮时金桥 学术报告线索

| 报告中的数据组合 | 规模 | 任务和条件 | 来源定位 | 可用性 |
|---|---|---|---|---|
| DHOR 混淆类与多源背景 | Obfs4 67,274，Meek 25,539，WebTunnel 39,760，Malicious DoH 12,271，背景约 1.3×10⁸ TCP 流 | 五分类，含 Office、MAWI 与其他公共背景，具体划分待补核 | [[03-paper-notes/2026-COSINT-北邮时金桥\|2026-COSINT-北邮时金桥]] 第 26–31 页 | 自采部分 unknown，完整组合 unknown |
| DHBCorr 合并关联数据 | DeepCoFFEA 29,576 + DeepCorr 7,324，每侧测试 20,113 条 | 按报告链路/网站互斥，约 4.05×10⁸ 候选对 | [[03-paper-notes/2026-COSINT-北邮时金桥\|2026-COSINT-北邮时金桥]] 第 46 页 | 合并划分与处理产物 unknown |

以上登记报告使用的数据组合，数量和标签按其对应工作解释。


## 2026-11-18　新数据集及新评估口径

| 数据集或设置 | 任务 | 数据类型 | 规模 | 特点 | 局限 | 相关论文 |
| --- | --- | --- | --- | --- | --- | --- |
| CryptoFormer 自建语料 | 多币种流量分类 | 节点日志对齐的子会话 | 18 种资产和背景，>188K 带标签会话流 | 同时包含明文与密文协议，来源于节点观测 | 公开入口待核。同连接/节点划分和密文对照需单列 | [[03-paper-notes/2026-TDSC-CryptoFormer__Multi-Currency_Traffic_Classification_Via_Two-Stage_Transformer_Architecture\|CryptoFormer]] |
| Threat2Traffic 采集语料 | 防御数据构建与行为覆盖 | 抓包与分样本行为参照 | 采样 1,077 个样本，八类。论文表 2 报 895 个有效样本 | 输入和行为验证使用不同来源 | 采样渠道和环境依赖造成选择性缺失 | [[03-paper-notes/2026-ICML-Threat2Traffic__Multi-Agent_Environment_Synthesis_for_Malware_Traffic_Generation_from_Threat_Intelligence\|Threat2Traffic]] |
| NF-UNSW-NB15 和 NF-CSE-CIC-IDS2018 v2/v3 | 流级异常检测 | 以 IP 构流图的 NetFlow | 四个版本 2.37M–20.12M 流 | 用于相同任务的不同拓扑规模和聚合版本 | v2/v3 聚合不同；图拓扑可见性及验证标签会影响结果 | [[03-paper-notes/2025-NIPS-Self-Supervised_Learning_of_Graph_Representations_for_Network_Intrusion_Detection\|GraphIDS]] |
| AnoShift / Kyoto-2006+ | 跨年份异常检测 | 分时期的流统计特征 | IID 2006–2010、NEAR 2011–2013、FAR 2014–2015 | 可对照源阈值直接迁移和目标良性再校准 | 年份与业务同时变化；再校准需登记目标域访问 | [[03-paper-notes/2026-TIFS-HAD__Hierarchical_Adversarial_Defense_for_Network_Intrusion_Detection\|HAD]] |
| SEDMS 四个遥测子集 | 流类型聚类与异常检测 | 按设备的包级遥测快照 | N-BaIoT 两个设备、Kitsune 两个子集；每个快照 115 指标 | 可评估空间及指标比例与下游性能 | 类型顺序拼接构造部分变化；不同于自然时间留出 | [[03-paper-notes/2026-TON-SEDMS__Space-Efficient_Dynamic_Metric_Selection_for_Streaming_Telemetry_in_Edge_Networks\|SEDMS]] |
| CAIDA15 / CAIDA19 与 MAWI samplepoint-F | 流大小估计及跨域校正 | 已匿名化骨干 trace | CAIDA 各 60 trace，MAWI 2024 两个 15 分钟 trace | 适合观察内存与流量偏斜变化 | 基准为管理面流大小误差，需另测检测 | [[03-paper-notes/2026-TON-Post-Sketch_Machine_Learning_for_Accurate_Flow-Size_Estimation_Across_Sketch_Structures\|PS-ML]] |
| SaTor 配对 RTT 与模拟电路 | Tor 链路时延 | 中继对与电路 RTT | 约 10 万仿真电路，局部双宿主实际测量 | 能比较相同电路的底层路由 | 模拟校准范围与实际部署覆盖分别记录 | [[03-paper-notes/2026-S&P-SaTor__Exploring_Satellite_Routing_in_Tor_to_Reduce_Latency\|SaTor]] |

## 2026-11-18　深读证据补充

| 资料 | 可复用的评估分组 | 依据 |
| --- | --- | --- |
| [[03-paper-notes/2026-ICML-Threat2Traffic__Multi-Agent_Environment_Synthesis_for_Malware_Traffic_Generation_from_Threat_Intelligence\|Threat2Traffic]] | 样本家族、情报来源和独立行为参照分组。失败样本仍进入覆盖分母。 | §4.1、§4.5、附录 C.2 |
| [[03-paper-notes/2026-S&P-A_Context_Is_Worth_a_Thousand_Lies__Evading_Intrusion_Detectors_via_Intelligent_Context_Distortion\|Contorter]] | DARPA E3 分模型核对切分与正例类型。UNICORN、StreamSpot 用图级标签。 | §4、附录 B |
| [[03-paper-notes/2026-S&P-CenRL__A_Framework_for_Performing_Intelligent_Censorship_Measurements\|CenRL]] | 同候选池的受控比较与不同候选池的实测对照分别汇总。 | §5.1–5.2 |
| [[03-paper-notes/2026-TDSC-Trustworthy_Traffic_Analysis_via_Large_Language_Models\|MPA-LLM]] | 区分随机插补、连续预测和规则标注异常。联合与分开训练单列。 | §III-G、§IV-D/E |

## 2026-12-07　新增数据与划分口径

| 数据或子集 | 论文 | 规模及构成 | 使用条件 |
| --- | --- | --- | --- |
| Appsniffer 原始侧子集 | [[03-paper-notes/2026-TON-FlowETC__Behavioral_Modeling_and_Adaptive_Decision_for_Encrypted_Traffic_Classification\|FlowETC]] | 150 应用，原始侧；开放对照为 75 已知、75 仅测试类别 | 先用 Appsniffer 原始流；校园另用锚点。 |
| AURORA 纵向评估组合 | [[03-paper-notes/2026-TDSC-AURORA-ETC__Lifelong_Encrypted_Traffic_Classification_Through_Self-Supervised_Pretraining_and_AutoML-Guided_Adaptation\|AURORA-ETC]] | 24 个等流数前后不重叠窗 | 复用公开基准并另列校园轨迹；时间戳缺失采用原顺序。 |
| DoH 环境组合与 CSD | [[03-paper-notes/2026-CCS-Frequency-Domain_Mixing_Data_Augmentation_for_Malicious_Traffic_Detection\|Frequency-Domain Mixing]] | D1–D4 人工环境对照，D5–D6 真实日期划分 | 公开原语料重组；CSD 为作者私有。 |
| Žiža、GraphTunnel 混合与多域名验证集 | [[03-paper-notes/2026-CCS-RT-MD__Host-Centric_Real-Time_Detection_of_Multi-Domain_DNS_Data_Exfiltration\|RT-MD]] | 约 3507 万／7.81 亿／2.34 万查询，阳性主机 2／19／9 | 三组数据分别为公开、混合和全阳性模拟。 |
| CE-450×6 | [[03-paper-notes/2026-TON-Learning_Invariant_Website_Fingerprints_Across_Heterogeneous_Encrypted_Proxy_Environments\|X-EPRINT]] | 450 站点 × 六环境 × 每站每环境 50 次 | 在加密代理客户端与服务器间捕获；代理日志辅助真值。 |
| Correlated GTT23 / Correlated CellFlow | [[03-paper-notes/2026-CCS-Brewing_Under_Pressure__More_Realistic_Tor_Flow_Correlation_Considering_Low_FPRs\|ESPRESSO]] | GTTCorr-All 使用 10,000 训练和 9,000 测试实例 | 转换配对和双侧实测配对各有来源。 |
| Snowflake 2025 纵向观测 | [[03-paper-notes/2026-CCS-Evaluating_Practical_Enumeration_and_Blocking_Attacks_on_the_Snowflake_Circumvention_System\|Snowflake 韧性测量]] | 48 天累计超过 21,000 个代理 IP | 真实有限观测与仿真数据分开。 |
| Firefox Release 遥测 2026-03/04 | [[03-paper-notes/2026-CCS-Large-Scale_Measurement_and_Real-World_Mitigation_of_Web_Browser_Fingerprinting_in_the_Wild\|Firefox 指纹防护测量]] | 近 2500 万客户端，133 项特征和 708 项测量 | 按操作系统和浏览器防护阶段统计。 |
| LearnedFP 众包设备回访 | [[03-paper-notes/2026-CCS-When_Tracking_Learns__Learning-Based_Browser_Fingerprinting_Under_Anti-Fingerprinting_Defenses\|LearnedFP]] | 完整图库 3,303/3,896；跨期与冷启动分设 | 回访真值基于参与者与设备一致性筛选。 |
| PVParser 三套工业测试床 | [[03-paper-notes/2026-CCS-Recovering_Process_Variables_from_Industrial_Network_Traffic_via_Search-Based_Optimization\|PVParser]] | SWaT、WADI 与 SCADA-N | 字段真值依赖 historian；SCADA-N 用于周期校核。 |
| IPv6 D1–D5 | [[03-paper-notes/2026-TIFS-IPv6_Address_Correlation_Attacks_on_Encrypted_Traffic_via_Self-Supervised_Contrastive_Learning\|6Falcon]] | 2,492 用户，5,359 临时 IPv6 地址 | 持久标识构建标签；主任务用 TLS 观察。 |
| 两类海域水声信道场景 | [[03-paper-notes/2026-TIFS-OceanWhisper__A_Covert_Communication_Scheme_for_Time-Varying_Underwater_Acoustic_Channels\|OceanWhisper]] | 近岸 Rician 与外海 Rayleigh 条件 | 实测传播条件驱动仿真。 |

## 数据集中的环境混杂与划分泄漏

同一条流的包分散在训练和测试两侧，会泄露连接身份。按流隔离之后，设备或采集平台仍可能与标签绑定。对照论文时，分别记录**标签如何产生、哪些样本同源、哪类环境真正留出**。

| 论文与数据 | 原文中的控制或发现 | 复核时还要问什么 |
|---|---|---|
| [[03-paper-notes/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification\|The Sweet Danger of Sugar]] · TLS-120，表 6 | ET-BERT 单包分类按包划分为 97.4%，按流划分为 28.0% | 同一访问的其他连接、重放副本和窗口是否也成组隔离？ |
| [[03-paper-notes/2026-TNSM-TunnelEye_An_Explainable_Framework_for_Real-Time_Detection_of_Malicious_DoH_Traffic_in_High-Speed_Backbone_Networks\|TunnelEye]] · CIRA-CIC-DoHBrw-2020，§V-I | 作者把两类流量包长众数中 68 与 66 字节的差异追溯到采集平台上的 ACK | 两类能否在相同平台采到？输入长度是否含链路头和纯 ACK？ |
| [[03-paper-notes/2024-NDSS-On_Precisely_Detecting_Censorship_Circumvention_in_Real-World_Networks\|校园 Wi-Fi 同点采集]] · 校园网，§III-A、IV | 8 台爬虫接入产生背景的校园 Wi-Fi，复用镜像设备，按目的主机隔离 | 实验终端与自然用户的操作节奏能否单独区分类别？ |
| [[03-paper-notes/2025-CCS-Training_Robust_Classifiers_for_Classifying_Encrypted_Traffic_under_Dynamic_Network_Conditions\|MetaTraffic]] · Application-ALL，§5.1–5.2 | 在四条跨国路径上重放原始流，轮流留出一路 | 新路径是否仍使用同一原始业务实例？ |
| [[03-paper-notes/2026-TON-Learning_Invariant_Website_Fingerprints_Across_Heterogeneous_Encrypted_Proxy_Environments\|X-EPRINT]] · CE-450×6，§V-D | 六种浏览器与代理组合轮流留一，未知环境平均 F1 为 0.783，VF 为 0.538 | 留出的是新组合，还是从未见过的软件？最差环境如何？ |
| [[03-paper-notes/2026-IWQoS-Odysseus__A_Context-Level_Pre-training_Framework_for_Out-of-Distribution_Encrypted_Traffic_Classification\|Odysseus]] · §V-B | 先分原始抓包，再生成滑窗，用源域验证集选参 | 测试阶段可否使用邻接流？抓包文件之外是否仍共享设备？ |

**复用时先画类别 × 环境计数表。** 若正类全来自 A、负类全来自 B，优先补采 A 的负类和 B 的正类。每格分别记录独立设备、会话、访问和流数。环境可被预测只说明输入包含相关信息。还要观察打破类别与环境关联后，固定分类器的错误是否随环境变化。

采集与分组设计（本地） · [[06-tasks/network-traffic-measurement#观测位置与跨点配对|观测点复核]]

## 关联研究问题与对照

[[14-evaluation-protocols/environment-holdout|环境混杂与留出]] · [[14-evaluation-protocols/split-independence|划分单位、预测单位与样本独立性]] · [[14-evaluation-protocols/cohort-retention|样本过滤、可见性与分母]] · [[00-dashboard/research-workbench|研究工作台]]
