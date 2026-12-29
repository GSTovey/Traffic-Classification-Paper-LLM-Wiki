<!-- knowledge-index:start -->
# 实验条件与反证

[[research-workbench|工作台]] · [[proposition-index|签审状态]] · [[evidence-review-20261228|逐项复核]]

按命题分组。方向只对对应命题成立。相同谱系不累加为独立验证。旧签审的暂停项不展示旧数值。

## EV-V2-SOK-CIPHERTEXT

**CLM-0001** · verified · supports · direct · [[03-paper-notes/2025-S&P-SoK_Decoding_the_Enigma_of_Encrypted_Network_Traffic_Classifiers|主笔记]] · [[00-inbox/PDFs/2025-S&P-SoK_Decoding_the_Enigma_of_Encrypted_Network_Traffic_Classifiers.pdf#page=10|原文]] PDF 第10、12–13页，§5.3.3、§5.3.8，Tables 4–5

E1 隔离加密载荷。E2 将载荷内容置零，E3 换成伪随机字节。正文报告 ET-BERT 的 E1、E2、E3 平均准确率均约 0.12。

- 任务与数据　加密流量分类。CipherSpectrum、CSTNET-TLS1.3
- 观测位置与单位　捕获会话 / TCP/UDP 会话样本
- 输入与划分　E1/E2/E3 的载荷变体 / 论文的固定抽样与变换协议
- 指标与边界　accuracy。作者所测分类器、数据与随机化设定
- 研究谱系　sok-enigma-2025。数据谱系　cipherspectrum、cstnet-tls13

## EV-V2-LEAKAGE-THEOREM

**CLM-0002** · verified · supports · direct · [[03-paper-notes/2026-AES-The_Inevitability_of_Side-Channel_Leakage_in_Encrypted_Traffic|主笔记]] · [[00-inbox/PDFs/2026-AES-The_Inevitability_of_Side-Channel_Leakage_in_Encrypted_Traffic.pdf#page=13|原文]] PDF 第13–15页，§4，Definition 2–3、Assumption 1、Theorem 1

对先验均为正的一对语义，在映射非退化、语义区分度、Lipschitz 连续性以及代价与区分度满足界的条件下，定理给出正互信息下界。

- 任务与数据　二元语义侧信道。not_applicable
- 观测位置与单位　形式化观测变量 / 语义对与轨迹
- 输入与划分　可观察的流量轨迹统计 / not_applicable
- 指标与边界　互信息下界。定理所列假设与下界为正的区间
- 研究谱系　inevitability-side-channel。数据谱系　not_applicable

## EV-V2-BIAS-FIELD

**CLM-0003** · verified · neutral · indirect · [[03-paper-notes/2026-arXiv-Bias_in_the_Shadows__Explore_Shortcuts_in_Encrypted_Network_Traffic_Classification|主笔记]] · [[00-inbox/PDFs/2026-arXiv-Bias_in_the_Shadows__Explore_Shortcuts_in_Encrypted_Network_Traffic_Classification.pdf#page=5|原文]] PDF 第5–9页，§4，跨语料 SII 干预结果

作者在多套语料上分别改变协议标识与时间相关输入。部分 Ransomware、USTC 条件下的指标变化与其他数据不同。

- 任务与数据　流量分类与快捷特征分析。六套基准，见论文数据表
- 观测位置与单位　既有与新采语料 / 论文的包/流分类样本
- 输入与划分　字段随机化或消融 / 各套语料干预与模型协议
- 指标与边界　分类指标。数据和遮蔽条件依赖
- 研究谱系　bias-shadows-2026。数据谱系　cstnet-tls13、iscxvpn2016、ustctfc2016、bias-ransomware、bias-other-captures

## EV-V2-SWEET-SPLIT

**暂停引用**。旧列误读，永久停用该版。2026-12-28 已由 CLM-0801 的两条证据替代。 [[evidence-review-20261228#四格复核|修订案]]

## EV-V2-SOK-CORPUS

**CLM-0004** · verified · supports · direct · [[03-paper-notes/2025-S&P-SoK_Decoding_the_Enigma_of_Encrypted_Network_Traffic_Classifiers|主笔记]] · [[00-inbox/PDFs/2025-S&P-SoK_Decoding_the_Enigma_of_Encrypted_Network_Traffic_Classifiers.pdf#page=8|原文]] PDF 第8–9页，§5.1.3，Fig. 2a

作者的加密会话分析给出 ISCXVPN2016 与 USTC-TFC2016 的未加密比例分别为 98.9% 和 94.7%。

- 任务与数据　数据集加密组成测量。ISCXVPN2016、USTC-TFC2016
- 观测位置与单位　发布样本 / 会话
- 输入与划分　论文定义的会话/协议识别判定 / 数据集盘点；无需分类训练
- 指标与边界　未加密会话占比。作者核查版本和加密识别口径
- 研究谱系　sok-enigma-2025。数据谱系　iscxvpn2016、ustctfc2016

## EV-V2-CRYPTO-CONTENT

**CLM-0005** · verified · supports · direct · [[03-paper-notes/2026-TDSC-CryptoFormer__Multi-Currency_Traffic_Classification_Via_Two-Stage_Transformer_Architecture|主笔记]] · [[00-inbox/PDFs/2026-TDSC-CryptoFormer__Multi-Currency_Traffic_Classification_Via_Two-Stage_Transformer_Architecture.pdf#page=8|原文]] PDF 第8–9、13页，§V-A、§V-G，Table IV、Fig. 8

在明密文协议混合的完整 18 种资产数据上，Fig. 8 报告去掉包内容模块（w/o P）使 accuracy 和 F1 下降最大。

- 任务与数据　币种分类。CryptoFormer 构造的完整 18 种加密货币资产数据
- 观测位置与单位　混合币种流量 / 按五元组及会话片段组织的样本
- 输入与划分　定长包内容、行为与方向视图 / 作者基准的训练/测试协议
- 指标与边界　accuracy、macro-F1。明密文混合任务与所测骨干
- 研究谱系　cryptoformer。数据谱系　cryptoformer-mixed-15

## EV-V2-IMC-REPLICATION

**CLM-0006** · verified · supports · direct · [[03-paper-notes/2026-IMC-Replicability__Challenging_the_Myth_of_Randomness_Patterns_in_Encrypted_Traffic|主笔记]] · [[00-inbox/PDFs/2026-IMC-Replicability__Challenging_the_Myth_of_Randomness_Patterns_in_Encrypted_Traffic.pdf#page=8|原文]] PDF 第8–11页，§5.2、§6，统计与会话长度对照

按会话隔离及控制序列长度后，所复核的 DFT 与随机性统计表现不能稳定复现先前所称的密码或应用判别力；论文指出混杂包括会话和长度。

- 任务与数据　密文统计复核。论文重采 TLS 与所复现实验
- 观测位置与单位　本地复核采集 / 包或会话，按实验配置
- 输入与划分　DFT 与随机性统计；会话和长度对照 / 泄漏性按包划分与按会话划分并列
- 指标与边界　分类性能与检验通过分布。所复核统计特征、采集和密码配置
- 研究谱系　imc-randomness-replication。数据谱系　imc26-cipher-replication

## EV-V2-BTR-BLOCK

**CLM-0007** · verified · neutral · indirect · [[03-paper-notes/2025-ICNP-BTRFormer__Hierarchical_Learning_of_Encrypted_Traffic_Using_a_Masked_Autoencoder_with_Block-Based_Traffic_Representation|主笔记]] · [[00-inbox/PDFs/2025-ICNP-BTRFormer__Hierarchical_Learning_of_Encrypted_Traffic_Using_a_Masked_Autoencoder_with_Block-Based_Traffic_Representation.pdf#page=3|原文]] PDF 第3–4、8–9页，§III-A、§IV-D，Tables II–III

论文采用 AES 启发的 16 字节输入组织，并在既有基准上报告表示与预训练消融。

- 任务与数据　加密流量分类。ISCXTor2016、ISCX-VPN、CIC-IoT2022、USTC-TFC2016
- 观测位置与单位　所用基准捕获 / 流样本
- 输入与划分　按块组织的包内容/表示 / 作者各任务协议
- 指标与边界　F1 等。块表示与预训练消融
- 研究谱系　btrformer-icnp-2025。数据谱系　iscxtor2016、iscxvpn2016、ciciot2022、ustctfc2016

## EV-V2-SWEET-BASELINES

**CLM-0101** · verified · supports · direct · [[03-paper-notes/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification|主笔记]] · [[00-inbox/PDFs/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification.pdf#page=9|原文]] PDF 第9、11页，§5–6，Tables 3、7、8

TLS-120 按流划分且保留 IP 的 base 设置下，冻结 Pcap-Encoder macro-F1 为 63.7%，手工协议特征 LightGBM 为 82.4%；各自去 IP 后为 13.0% 和 40.6%。

- 任务与数据　TLS-120 判别。CSTNET-TLS1.3 TLS-120
- 观测位置与单位　捕获 TCP 流 / 包，按所属流划分
- 输入与划分　相同 base 输入来源；手工选取协议字段与冻结字节编码分别产生特征。Table 7–8 分列去 IP。 / 按流隔离
- 指标与边界　macro-F1。同任务、同划分，比较保留 IP 和去 IP 两个输入条件
- 研究谱系　sweet-danger-2025。数据谱系　cstnet-tls13

## EV-V2-NEST-GATE-CONTROL

**CLM-0102** · verified · supports · direct · [[03-paper-notes/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions|主笔记]] · [[00-inbox/PDFs/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions.pdf#page=13|原文]] PDF 第13–14页，§V-D、§VI RQ2，Fig. 5 和 Table III

确认集端到端 FS-Net 87.46%、NestTor 99.45% macro-F1；共用代理门控设置下分别为 99.50% 和 99.45%，配对差异区间含零。

- 任务与数据　Tor-over-Proxy 二类检测（ToP 与 Non-ToP）。NestTor Benchmark 2,300 流确认集
- 观测位置与单位　单一被动观测点 / 完整双向 TCP 流
- 输入与划分　外层流；分别比较原端到端及共享门控 / 域名和 capture 隔离
- 指标与边界　ToP/Non-ToP 二类 macro-F1 与配对 bootstrap 95% CI。本文 FS-Net 对照、门控和确认集
- 研究谱系　nesttor-tnsm-2026。数据谱系　nesttor-confirmatory

## EV-V2-FLOWSEM-FROZEN

**CLM-0103** · verified · neutral · indirect · [[03-paper-notes/2026-arXiv-Where_Do_Flow_Semantics_Reside__A_Protocol-Native_Tabular_Pretraining_Paradigm_for_Encrypted_Traffic_Classification|主笔记]] · [[00-inbox/PDFs/2026-arXiv-Where_Do_Flow_Semantics_Reside__A_Protocol-Native_Tabular_Pretraining_Paradigm_for_Encrypted_Traffic_Classification.pdf#page=6|原文]] PDF 第6–8页，§4.3–4.6，Table 2、Figs. 4–5

TLS-120 frozen 下，FlowSem-MAE macro-F1 51.3%，ET-BERT 为 4.6%，YaTC 为 27.6%。

- 任务与数据　加密流量分类。TLS-120、ISCX-VPN
- 观测位置与单位　数据集捕获 / 论文的下游样本
- 输入与划分　可见协议字段或各基线字节表示 / 冻结编码器；分类头单独训练
- 指标与边界　macro-F1。表示和可见字段不同的对照
- 研究谱系　flowsem-mae-2026。数据谱系　cstnet-tls13、iscxvpn2016

## EV-V2-GRAPHIDS-VERSIONS

**CLM-0104** · verified · supports · direct · [[03-paper-notes/2025-NIPS-Self-Supervised_Learning_of_Graph_Representations_for_Network_Intrusion_Detection|主笔记]] · [[00-inbox/PDFs/2025-NIPS-Self-Supervised_Learning_of_Graph_Representations_for_Network_Intrusion_Detection.pdf#page=8|原文]] PDF 第8–9页，§4.3–4.6，Table 3

在 CSE-CIC-IDS2018，GraphIDS 与 Anomal-E 的 PR-AUC 均值 v3 分别为 0.8819 和 0.2555，v2 分别为 0.9201 和 0.9287；论文说明版本间的流聚合与特征不同。

- 任务与数据　流级入侵检测。NF-CSE-CIC-IDS2018 v2/v3
- 观测位置与单位　流级记录 / NetFlow 流
- 输入与划分　NetFlow 特征及图结构 / 各版本自身划分；带标签验证选型/阈值
- 指标与边界　PR-AUC、macro-F1。同底层 CIC 语料的两种特征与聚合版本
- 研究谱系　graphids-2025。数据谱系　cic-ids2018-netflow

## EV-V2-ETBERT-PRETRAIN

**CLM-0201** · verified · supports · direct · [[03-paper-notes/2022-WWW-ET-BERT__A_Contextualized_Datagram_Representation_with_Pre-training_Transformers_for_Encrypted_Traffic_Classification|主笔记]] · [[00-inbox/PDFs/2022-WWW-ET-BERT__A_Contextualized_Datagram_Representation_with_Pre-training_Transformers_for_Encrypted_Traffic_Classification.pdf#page=7|原文]] PDF 第7页，§4.3，Table 4

ISCX-VPN-App 的 full packet ET-BERT F1 0.9395，对照 w/o pre-training(packet) 为 0.5638，相差 37.57 个百分点。

- 任务与数据　VPN 应用分类。ISCX-VPN-App
- 观测位置与单位　发布数据 / 包
- 输入与划分　论文的 packet Datagram2Token 表示 / 原论文划分
- 指标与边界　F1。原论文模型、任务及划分
- 研究谱系　etbert-www-2022。数据谱系　iscxvpn2016

## EV-V2-HF-SUPERVISED

**CLM-0202** · verified · supports · direct · [[03-paper-notes/2026-INFOCOM-HF-Transformer__A_Non-Pretrained_Encrypted_Network_Traffic_Classification_Model_Based_on_Packet_Header_Fields|主笔记]] · [[00-inbox/PDFs/2026-INFOCOM-HF-Transformer__A_Non-Pretrained_Encrypted_Network_Traffic_Classification_Model_Based_on_Packet_Header_Fields.pdf#page=2|原文]] PDF 第2、8页，§II、§IV，Tables I–IV

仅用选定包头字段，未经流量预训练的 HF-Transformer 在 CSTNET-TLS1.3 F1 为 0.9150；其余五个基准与任务结果见 Tables III–IV。

- 任务与数据　六个流量分类任务。ISCX、CSTNET-TLS1.3、USTC-TFC、三套流媒体任务
- 观测位置与单位　捕获后的协议头 / 作者构建的流样本
- 输入与划分　所选包头字段，比较字段可见性另审 / 原文各基准划分
- 指标与边界　F1。所用监督预算、已见数据与包头可见条件
- 研究谱系　hf-transformer-2026。数据谱系　iscxvpn2016、cstnet-tls13、ustctfc2016、hf-transformer-streaming

## EV-V2-GENETC-PRETRAIN

**CLM-0203** · verified · supports · direct · [[03-paper-notes/2026-TDSC-GenETC__Dynamic_Graph-enhanced_Fine-tuning_for_Encrypted_Traffic_Classification|主笔记]] · [[00-inbox/PDFs/2026-TDSC-GenETC__Dynamic_Graph-enhanced_Fine-tuning_for_Encrypted_Traffic_Classification.pdf#page=11|原文]] PDF 第11、14页，§IV-C.2，Table VII

Table VII 保留动态图模块并用随机初始化 BERT 直接微调，六个作者基准的 F1 均低于带预训练的对应值。

- 任务与数据　加密流量分类。GenETC 的六个数据集
- 观测位置与单位　图中流和边 / 流/跨流的动态图
- 输入与划分　字节及可观测的流拓扑 / 作者的目标域图和数据划分协议
- 指标与边界　分类 F1 等。保留图模块的消融条件
- 研究谱系　genetc-2026。数据谱系　iscxvpn2016、iscxtor2016、cstnet-tls13、genetc-other-benchmarks

## EV-V2-DF-DEFENSES

**CLM-0301** · verified · supports · direct · [[03-paper-notes/2018-CCS-Deep_Fingerprinting_Undermining_Website_Fingerprinting_Defenses_with_Deep_Learning|主笔记]] · [[00-inbox/PDFs/2018-CCS-Deep_Fingerprinting_Undermining_Website_Fingerprinting_Defenses_with_Deep_Learning.pdf#page=10|原文]] PDF 第10–11页，§5.6，Table 3

同篇闭集对照中，DF 在 WTF-PAD 数据为 90.7% accuracy，在对称 Walkie-Talkie 数据为 49.7%。

- 任务与数据　Tor 网站指纹闭集识别。DF 论文防御数据
- 观测位置与单位　Tor 客户端观测 / 网站访问 trace
- 输入与划分　防御后的流量形态 / 闭集训练与测试
- 指标与边界　accuracy。该数据与两种防御实例
- 研究谱系　df-ccs-2018。数据谱系　df18-defended-traces

## EV-V2-PALETTE-DEFINED

**CLM-0302** · verified · supports · direct · [[03-paper-notes/2024-S&P-Real-Time_Website_Fingerprinting_Defense_via_Traffic_Cluster_Anonymization|主笔记]] · [[00-inbox/PDFs/2024-S&P-Real-Time_Website_Fingerprinting_Defense_via_Traffic_Cluster_Anonymization.pdf#page=9|原文]] PDF 第9–10页，§6，Table 3

Palette 闭集 Table 3 报告 DF accuracy 20.27 ± 0.14%，带宽开销 84%，时间开销 9%。

- 任务与数据　Tor 网站指纹闭集防御评估。Palette 的闭集数据
- 观测位置与单位　作者 Tor 试验观测 / 站点访问 trace
- 输入与划分　防御后的流量形态 / 原文闭集防御数据，训练/验证/测试 8:1:1
- 指标与边界　accuracy、带宽开销、时间开销。Palette 实例、重训条件与这一数据
- 研究谱系　palette-sp-2024。数据谱系　palette24-traces

## EV-V2-ONLINE-WF

**CLM-0303** · verified · supports · direct · [[03-paper-notes/2022-USENIX-Online_Website_Fingerprinting__Evaluating_Website_Fingerprinting_Attacks_on_Tor_in_the_Real_World|主笔记]] · [[00-inbox/PDFs/2022-USENIX-Online_Website_Fingerprinting__Evaluating_Website_Fingerprinting_Attacks_on_Tor_in_the_Real_World.pdf#page=7|原文]] PDF 第7、10、12–13页，§6.3–6.4，Figs. 4、9–11

Fig. 9 在真实 Tor 的监控/未监控二分类设置中，top-100 组监控 1 或 5 个网站的平均精确率分别为 0.83 和 0.82，扩大集合后下降；sampled-1000 组低得多。

- 任务与数据　开放世界网站识别。Online WF 实验的真实 Tor 和受控抓取
- 观测位置与单位　真实 Tor 出口及比较中的入口 / 网站访问观测
- 输入与划分　Tor 入口/出口流量描述 / 真实未监控样本和不同目标集合；入口/出口分开比较
- 指标与边界　Fig. 9 average precision；Fig. 8 的准确率为另一分析。作者的真实 Tor 观测、站点筛选与监控/未监控任务
- 研究谱系　online-wf-usenix-2022。数据谱系　onlinewf22-tor

## EV-V2-WF-DRIFT-AION

**CLM-0304** · verified · neutral · indirect · [[03-paper-notes/2026-TDSC-Drift-Aware_Adaptive_Website_Fingerprinting|主笔记]] · [[00-inbox/PDFs/2026-TDSC-Drift-Aware_Adaptive_Website_Fingerprinting.pdf#page=8|原文]] PDF 第8–9页，§V-A、§V-B，Table II

Aion 区分源和目标站点时间点，报告 14–270 天条件的适配比较；目标适配数据与目标测试数据分开。

- 任务与数据　Tor 网站指纹时间漂移。Aion 270 天语料
- 观测位置与单位　作者 Tor 客户端捕获 / 站点访问 trace
- 输入与划分　分时间段观测与适配样本 / 按目标时间点划分；训练是否使用目标域数据为单独条件
- 指标与边界　F1。时间漂移协议和闭、开放世界设置
- 研究谱系　aion-tdsc-2026。数据谱系　aion-tor-270day

## EV-V2-WF-REALITY

**CLM-0304** · verified · neutral · indirect · [[03-paper-notes/2026-arXiv-Reality_Check_for_Tor_Website_Fingerprinting_in_the_Open_World|主笔记]] · [[00-inbox/PDFs/2026-arXiv-Reality_Check_for_Tor_Website_Fingerprinting_in_the_Open_World.pdf#page=1|原文]] PDF 第1–2、12–13页，摘要、评估指标与 Table 3 的 Real-world setting

论文整理超过 80 万条 Tor trace；Table 3 在其 real-world 配置报告 DF 的 π₁₀ 为 0.956、召回为 0.922。

- 任务与数据　Tor 开放世界网站指纹。Reality Check 的真实与控制流量
- 观测位置与单位　论文客户端视角采集与背景样本 / 网站访问 trace
- 输入与划分　Tor trace 行为特征 / 论文所列非合并对照；合并结果另报
- 指标与边界　π₁₀、recall。约 9% 基率，站点和来源按作者设置
- 研究谱系　real-wf-2026。数据谱系　reality-check-tor-traces

## EV-V2-MM4FLOW-MODAL

**CLM-0401** · verified · supports · direct · [[03-paper-notes/2025-CCS-MM4flow__A_Pre-trained_Multi-modal_Model_for_Versatile_Network_Traffic_Analysis|主笔记]] · [[00-inbox/PDFs/2025-CCS-MM4flow__A_Pre-trained_Multi-modal_Model_for_Versatile_Network_Traffic_Analysis.pdf#page=10|原文]] PDF 第10–12页，§6，Table 3

DataCon2021-p2 的 BERT-ps SFT F1 0.8999，BERT-bytes SFT 为 0.0125；Browser 的相应结果为 0.8580 与 0.9903。

- 任务与数据　隧道网站识别与浏览器分类。MM4flow 的六个公开基准
- 观测位置与单位　作者数据的流量观测 / flow
- 输入与划分　包长序列或论文的输入字节流，另有融合 / 各任务论文划分，SFT 单视图对照
- 指标与边界　论文表中的 F1。所测视图及任务；纯密文字节归因另审
- 研究谱系　mm4flow-ccs-2025。数据谱系　datacon2021-p2、mm4flow-browser

## EV-V2-BPFDAG-ABLATION

**CLM-0402** · verified · supports · direct · [[03-paper-notes/2026-TIFS-BPF-DAG__Byte-Packet-Flow_Features_Fusion_via_Dynamic_Attributed_Graph_for_Reliable_Encrypted_Traffic_Classification|主笔记]] · [[00-inbox/PDFs/2026-TIFS-BPF-DAG__Byte-Packet-Flow_Features_Fusion_via_Dynamic_Attributed_Graph_for_Reliable_Encrypted_Traffic_Classification.pdf#page=11|原文]] PDF 第11–12页，§V-C，Table VIII

ISCX-VPN 的作者试验中 Full accuracy 0.9912，w/o T 0.8440，w/o S 0.9793，Concat 0.9742，Average 0.9587。

- 任务与数据　ISCX-VPN 流分类。ISCX-VPN
- 观测位置与单位　作者的流量数据 / flow
- 输入与划分　包字节、包级和流级视图 / 作者同一消融设置
- 指标与边界　accuracy。该骨干、各视图及已试融合方式
- 研究谱系　bpf-dag-tifs。数据谱系　iscxvpn2016

## EV-V2-HYTMTC-FUSION

**CLM-0403** · verified · neutral · indirect · [[03-paper-notes/2026-TNSM-HyTMTC__A_Pre-Training_Method_for_Multi-Scenario_Network_Traffic_Classification_With_Hybrid_Transformer-Mamba|主笔记]] · [[00-inbox/PDFs/2026-TNSM-HyTMTC__A_Pre-Training_Method_for_Multi-Scenario_Network_Traffic_Classification_With_Hybrid_Transformer-Mamba.pdf#page=10|原文]] PDF 第10–11页，§IV-B.2，Table V

作者在六个可比较基准中把统一多模态 Token 序列与 MM4flow late fusion 结果并列，报告五个基准上的 F1 排序有利于自身模型。

- 任务与数据　多任务流量分类。论文 Table V 六组任务
- 观测位置与单位　各基准捕获 / 流
- 输入与划分　字节、包长度与方向；不同方法使用各自视图和骨干 / 原文比较设置
- 指标与边界　F1。同表任务内的完整系统对照
- 研究谱系　hytmtc-tnsm-2026。数据谱系　iscxvpn2016、hytmtc-other-benchmarks

## EV-V2-MET-EMBEDDING

**CLM-0501** · verified · supports · direct · [[03-paper-notes/2025-ESA-MET-LLM__Enhancing_Large_Language_Models_for_Malicious_Encrypted_Traffic_Detection|主笔记]] · [[00-inbox/PDFs/2025-ESA-MET-LLM__Enhancing_Large_Language_Models_for_Malicious_Encrypted_Traffic_Detection.pdf#page=10|原文]] PDF 第10–11页，§5.2–5.3，Tables 3–4

Table 3 去除 traffic tokenizer 后 F1 从 0.9610 到 0.8957。Table 4 领域表示 F1 0.9610、平均序列长度 1,247，Standard BPE 为 0.8839 与 2,847。

- 任务与数据　恶意加密流量检测。论文用于该消融的训练/测试语料
- 观测位置与单位　论文捕获样本 / 分类样本
- 输入与划分　本文分段并保留字段语义的流量表示 / 各表自身配置；Table 3 与 Table 4 分开
- 指标与边界　F1 与序列长度。本模型与 tokenizer 对照
- 研究谱系　met-llm。数据谱系　met-llm-eval

## EV-V2-TRAFFICFORMER-OVERLAP

**CLM-0502** · verified · supports · direct · [[03-paper-notes/2025-S&P-TrafficFormer_An_Efficient_Pre-trained_Model_for_Traffic_Data|主笔记]] · [[00-inbox/PDFs/2025-S&P-TrafficFormer_An_Efficient_Pre-trained_Model_for_Traffic_Data.pdf#page=4|原文]] PDF 第4页，§3.2.1 Data Preprocessing

论文用相邻字节形成重叠 bigram，再经 BPE 编码。该构造在 BPE 合并前共享邻接字节。

- 任务与数据　表示定义。not_applicable
- 观测位置与单位　not_applicable / byte/token
- 输入与划分　相邻字节 bigram 和 BPE / not_applicable
- 指标与边界　相邻输入组成。只涉及初始映射与重建时可能的邻接信息
- 研究谱系　trafficformer-sp-2025。数据谱系　not_applicable

## EV-V2-PACKETLOOM-PREPROCESSING

**CLM-0503** · verified · supports · direct · [[03-paper-notes/2026-INFOCOM-PacketLoom__A_Unified_Preprocessing_Framework_for_Multi-Modal_Network_Traffic_Analysis|主笔记]] · [[00-inbox/PDFs/2026-INFOCOM-PacketLoom__A_Unified_Preprocessing_Framework_for_Multi-Modal_Network_Traffic_Analysis.pdf#page=2|原文]] PDF 第2、5–6页，Fig. 1，§IV，Tables II–III

以 ISCX-VPN 复现 ET-BERT 和 YaTC 时，PacketLoom 显式记录去标识、采样和张量参数；Table II 对照同任务分类结果，Table III 对照预处理实现。

- 任务与数据　预处理复现。ISCX-VPN，ET-BERT 定义的 Service-level 子集
- 观测位置与单位　发布数据 / 包或流，依两条管线
- 输入与划分　显式的流量管线配置 / 同任务复现配置，论文 Table II
- 指标与边界　分类 Precision/Recall/F1 与实现规模。复现实验和工程口径
- 研究谱系　packetloom-2026。数据谱系　iscxvpn2016

## EV-V2-NEST-FACTORIZE

**CLM-0601** · verified · supports · direct · [[03-paper-notes/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions|主笔记]] · [[00-inbox/PDFs/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions.pdf#page=12|原文]] PDF 第12、14页，§V-E.2 和 §VI RQ3，Fig. 6

相同 99 维、RF、400 棵树总预算时，Independent Gate + Inner 94.12%，Flat Binary 86.67%，Shared Multi-task 88.11% macro-F1。

- 任务与数据　Tor-over-Proxy 二类检测结构对照。NestTor Benchmark
- 观测位置与单位　单一被动观测点 / 完整双向 TCP 流
- 输入与划分　99 维外层流行为；匹配 RF 和树预算 / 共用作者训练/验证划分、权重与阈值选择规则
- 指标与边界　ToP/Non-ToP 二类 macro-F1。匹配结构消融中的 RF 比较
- 研究谱系　nesttor-tnsm-2026。数据谱系　nesttor-confirmatory

## EV-V2-NEST-CONFIRM

**CLM-0602** · verified · supports · direct · [[03-paper-notes/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions|主笔记]] · [[00-inbox/PDFs/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions.pdf#page=13|原文]] PDF 第13–14页，§V-D 和 §VI RQ2，Table III

2,300 条双向流确认集上，Original 代理条件内层阈值的 ToP/Non-ToP macro-F1 为 99.45%，统一阈值为 99.41%。

- 任务与数据　Tor-over-Proxy 二类检测。NestTor Benchmark 2,300 条确认流
- 观测位置与单位　单一被动观测点 / 完整双向 TCP 流
- 输入与划分　外层 TCP 方向、长度、相对时间特征 / 域名与 capture 分组隔离
- 指标与边界　ToP/Non-ToP 二类 macro-F1。同一确认集的 Original 与 Uniform 阈值分别记录
- 研究谱系　nesttor-tnsm-2026。数据谱系　nesttor-confirmatory

## EV-V2-NEST-CALIBRATION

**CLM-0603** · verified · supports · direct · [[03-paper-notes/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions|主笔记]] · [[00-inbox/PDFs/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions.pdf#page=15|原文]] PDF 第15页和 Appendix B，§V-F.1、§VI RQ4，Table IV

使用 Pure Proxy 参考数据作目标阈值校准。Residual 在 Trojan 折 97.24%→93.60%，其余三个表中代理折改善。

- 任务与数据　留一代理的目标校准。NestTor Benchmark 四类代理
- 观测位置与单位　单一被动观测点 / 完整双向 TCP 流
- 输入与划分　目标 Pure Proxy 参考、源标签；不用目标 ToP 标签 / 留一代理；目标参考/测试隔离见原文
- 指标与边界　ToP/Non-ToP 二类 macro-F1，按代理折报告。四代理监督留出；VLESS 曾用于前置协议审计
- 研究谱系　nesttor-tnsm-2026。数据谱系　nesttor-confirmatory

## EV-V2-NEST-FROZEN-FPR

**CLM-0604** · verified · supports · direct · [[03-paper-notes/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions|主笔记]] · [[00-inbox/PDFs/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions.pdf#page=16|原文]] PDF 第16页及 Appendix C，§VI RQ4，Table VI Confirmatory 行及分背景统计

冻结 AND 在 11,131 条异质背景流产生 350 FP（3.14%）；同阈值检出确认集中 894/900 条 ToP（99.33%）。

- 任务与数据　混合背景误报和确认 ToP 检出。异质背景流和 NestTor 确认集中 ToP
- 观测位置与单位　单一被动观测点 / 完整双向 TCP 流
- 输入与划分　外层流行为和冻结 AND / 固定阈值；误报与召回分母分别报告
- 指标与边界　FPR 与 TPR。Table VI 固定工作点；背景与正类不是同一个流集合
- 研究谱系　nesttor-tnsm-2026。数据谱系　nesttor-confirmatory、nesttor-heterogeneous-background

## EV-V2-NEST-SWEPT-FPR

**CLM-0605** · verified · supports · direct · [[03-paper-notes/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions|主笔记]] · [[00-inbox/PDFs/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions.pdf#page=16|原文]] PDF 第16页，§VI RQ4，Table VI 后三行及同页连续乘积分数说明

乘积分数扫描的 110、11、1 条背景误报对应 0.99%、0.10%、0.01% FPR；相应确认 ToP TPR 为 94.44%、86.22%、72.33%。

- 任务与数据　异质背景阈值权衡。Table VI 的背景与确认集
- 观测位置与单位　单一被动观测点 / 完整双向 TCP 流
- 输入与划分　门控和内层分数乘积 / 在相同背景流及确认 ToP 参考流上扫描连续分数；描述性工作点
- 指标与边界　FPR 与 TPR。扫阈值曲线上的三个工作点
- 研究谱系　nesttor-tnsm-2026。数据谱系　nesttor-confirmatory、nesttor-heterogeneous-background

## EV-V2-NEST-LATER-RESEGMENT

**CLM-0606** · verified · supports · direct · [[03-paper-notes/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions|主笔记]] · [[00-inbox/PDFs/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions.pdf#page=15|原文]] PDF 第15–16页，§VI RQ3 Fig. 8、§VI RQ4 Table V

23,374 条后来采集流的二类 macro-F1 为 88.50%；Fig. 8 确认集的 512 B 重分段实验为 71.45%。

- 任务与数据　时间迁移与包边界敏感性。NestTor 后续采集与受控重分段
- 观测位置与单位　单一被动观测点 / 完整双向 TCP 流
- 输入与划分　冻结外层 TCP 特征；另做重分段控制 / 后续采集隔离；重分段采用原文压力测试
- 指标与边界　ToP/Non-ToP 二类 macro-F1。两种不同的压力测试，统一用原文各自对照
- 研究谱系　nesttor-tnsm-2026。数据谱系　nesttor-later、nesttor-confirmatory

## EV-V2-COSINT-DHOR

**CLM-0607** · verified · supports · direct · [[03-paper-notes/2026-COSINT-北邮时金桥|主笔记]] · 原文（本地存档） 幻灯片第27、31页，DHOR Table IV 及脚注、Tables VII–VIII

第 27 页 Table IV 在 λ≈1.24×10⁻⁶ 时报告总体精确率 81.94%、FPR 1.43×10⁻⁶。λ 为混淆流与背景流数量比，整体微平均包含各类误报，四类各 160 个正样本，各指标逐轮计算后对五轮取均值。

- 任务与数据　单流五分类，四类混淆目标与背景。2026 COSINT 报告队列
- 观测位置与单位　报告所示单流观测 / 单流
- 输入与划分　报告所示编码和邻域方案 / 每个目标类 160 个正样本，整体 640 个。完整划分和逐轮计数未载
- 指标与边界　总体精确率和 FPR，五轮各自计算后取均值。COSINT 2026 幻灯片的作者报告值与表格口径，report-only
- 研究谱系　cosint26-dhor。数据谱系　unknown

## EV-V2-COSINT-DHBCORR

**CLM-0608** · verified · supports · direct · [[03-paper-notes/2026-COSINT-北邮时金桥|主笔记]] · 原文（本地存档） 幻灯片第48–50页，DHBCorr Tables 2–3、Fig. 7

第 48 页 Table 2 的每侧 N=20,000 列报告精确率 99.33%、TPR 84.85%、FPR 2.9×10⁻⁷。第 49 页 Table 3 在每侧 23,312 条流、5 秒窗口下报告约 5.4×10⁸ 候选流对与 1.1×10⁸ 对/秒。

- 任务与数据　双侧候选流对关联。2026 COSINT 报告队列
- 观测位置与单位　两观测侧 / 候选关联流对，规模按每侧流数 N
- 输入与划分　双侧候选匹配 / 精度扫描每侧 N=20,000。5 s 吞吐另设每侧 N=23,312。完整候选构造未载
- 指标与边界　关联精确率、TPR、FPR 与另测候选对吞吐。COSINT 2026 幻灯片的作者报告值与表格口径，report-only
- 研究谱系　cosint26-dhbcorr。数据谱系　unknown

## EV-V2-RTT-PROXY-ADJACENT

**CLM-0609** · verified · neutral · indirect · [[03-paper-notes/2025-NDSS-The_Discriminative_Power_of_Cross-layer_RTTs_in_Fingerprinting_Proxy_Traffic|主笔记]] · [[00-inbox/PDFs/2025-NDSS-The_Discriminative_Power_of_Cross-layer_RTTs_in_Fingerprinting_Proxy_Traffic.pdf#page=7|原文]] PDF 第7–10页，评估设置与网络地点结果表

作者用跨层时延观测代理链路，报告不同网络地点的表现差异。

- 任务与数据　代理识别。论文多地点代理测量
- 观测位置与单位　代理相关路径 / 论文的代理观测样本
- 输入与划分　跨层 RTT 统计 / 各地点和阈值设置以原文为准
- 指标与边界　作者检测指标。代理识别与路径测量条件
- 研究谱系　cross-layer-rtt-ndss-2025。数据谱系　cross-layer-rtt-proxy-cohorts

## EV-20261207-0701

**CLM-0701** · verified · supports · direct · [[03-paper-notes/2026-TON-FlowETC__Behavioral_Modeling_and_Adaptive_Decision_for_Encrypted_Traffic_Classification|主笔记]] · [[00-inbox/PDFs/2026-TON-FlowETC__Behavioral_Modeling_and_Adaptive_Decision_for_Encrypted_Traffic_Classification.pdf#page=12|原文]] PDF 第 12 页，§V-D，Table V；PDF 第 15 页，Table VII

FlowETC 在 Appsniffer 原始侧流量 Table V 的 F1 为 0.9242，去掉包大小分布或流复用特征分别为 0.9150 和 0.9196。

- 任务与数据　原始侧应用识别与特征消融。Appsniffer 150 应用，VPN 转发前的原始侧流量
- 观测位置与单位　公开数据使用 VPN 转发前的原始侧流量。校园部署使用网络监测到的流及可确认的锚点标签。 / 双向流
- 输入与划分　包方向、大小与到达时序形成的流统计，还使用流复用相关的历史行为。 / 公开集按 80/20 训练和评估，表 V 与 VII 的同任务比较。未知类和校园实验分开。
- 指标与边界　F1（表 V、VII）。校园实验将未标注流当负类计算 UB-FPR。锚点召回只覆盖锚点子集，两项指标无法拼成带完整真值的 ROC。作者另在 §VI 说明 VPN 内部应用识别和 QUIC 多子流聚合的适用限制。供档 PDF 是接收稿，Crossref 的 1–1 属在线题录占位页码。
- 研究谱系　doi:10.1109/ton.2026.3757888。数据谱系　appsniffer-public

## EV-20261207-0702

**CLM-0702** · verified · supports · direct · [[03-paper-notes/2026-TDSC-AURORA-ETC__Lifelong_Encrypted_Traffic_Classification_Through_Self-Supervised_Pretraining_and_AutoML-Guided_Adaptation|主笔记]] · 原文（本地存档） PDF 第 13 页，§VI-A，Table III

在 AURORA-ETC Table III 的共享表征纵向对照中，ISCX-VPN 和 ISCX-Tor 于 W24 的 macro-F1 分别为 93.8% 和 89.5%。

- 任务与数据　漂移条件下的终身加密流量分类。ISCX-VPN 与 ISCX-Tor 的顺序窗口，表 III 受控比较
- 观测位置与单位　双向流监测与按采集顺序组织的离线回放为主要评估，另列匿名校园采集案例。 / 双向流及由连续流构成的适配窗口
- 输入与划分　包大小、方向、到达间隔组成的双向流序列。中等漂移更新可查验少量标签，并使用弱标签和历史回放。 / W1–W24 为近等流量的连续不重叠窗，先按可用时间戳排序，缺失时保留原会话/时间箱顺序。训练与适配使用较早窗，后窗评估。窗编号与自然周不同。
- 指标与边界　macro-F1 与 OOD AUROC。最新协议覆盖有限。ISCX-VPN/Tor 的主结果需与补充 QUIC 案例分开引用，不能凭预训练材料把它们视作纯现代密文基准。受控基线共享预训练表示，无法据此量化预训练本身相对于随机初始化的贡献。供档为 IEEE 接收稿，使用 DOI 返回的题录字段。
- 研究谱系　doi:10.1109/tdsc.2026.3753610。数据谱系　iscx-vpn、iscx-tor

## EV-20261207-0703

**CLM-0703** · verified · supports · direct · [[03-paper-notes/2026-CCS-Frequency-Domain_Mixing_Data_Augmentation_for_Malicious_Traffic_Detection|主笔记]] · [[00-inbox/PDFs/2026-CCS-Frequency-Domain_Mixing_Data_Augmentation_for_Malicious_Traffic_Detection.pdf#page=10|原文]] PDF 第 10 页，§5.2，Table 2

在频域混合论文 D2 的 LSTM 试验中，相较 NoAug，增强提高 F1（0.3865 至 0.9182）并提高实测 FPR（0.0006 至 0.0045）。

- 任务与数据　跨分布恶意流量二分类。CIRA-CIC-DoHBrw2020，人工跨域 D2
- 观测位置与单位　公开测试床、骨干链路和私有真实环境的流，增强在离线训练特征上进行。 / 恶意或正常标签的流和包特征序列
- 输入与划分　包长序列。部分底层检测器额外使用方向和包间隔，依模型配置。 / 人工数据以浏览器、DoH 服务组合和攻击环境/来源构成 D1–D4；真实数据 D5–D6 按采集日期划分。训练侧再分验证以检查 ID，留出环境/日期衡量 OOD。
- 指标与边界　F1 与 FPR。二分类平均指标会掩盖低误报区域的负迁移。D1–D3 同时改变浏览器、解析服务或恶意流量来源，不能由单次对照分离这些因素。MAWILab 的标签噪声和 CSD 私有采集限制跨站复核。§5.4 还报告同分布收益和代价。MinerU 个别数学符号有替换字符，表值取 PDF。
- 研究谱系　doi:10.1145/3830454.3846642。数据谱系　cira-cic-dohbrw2020

## EV-20261207-0704

**CLM-0704** · verified · supports · direct · [[03-paper-notes/2026-CCS-RT-MD__Host-Centric_Real-Time_Detection_of_Multi-Domain_DNS_Data_Exfiltration|主笔记]] · 原文（本地存档） PDF 第 10 页，§5.3，Table 2

RT-MD 在 GraphTunnel 混合背景、目标 FPR 0.001 的校准条件下，Table 2 报告主机级 TPR 0.9474 与实测 FPR 0.0007。

- 任务与数据　可见 DNS 查询的主机级数据外泄检测。GraphTunnel 混合校园背景，表 2 D_G 行
- 观测位置与单位　DNS 网关日志或能读到查询名的递归处理位置，根据客户端来源聚合。 / 查询逐条处理，检测与 FPR 的真值单位为主机
- 输入与划分　DNS 查询名、查询时间和用于归并客户端的主机标识。 / 历史背景供初始化和调门限，另留评估。GraphTunnel 经过来源映射并混入校园背景。部署设独立预热、调门限和三天评估区段。
- 指标与边界　实测 TPR/FPR。NAT 共享 IP、反向 DNS、邮件服务等会改变主机聚合与误报。D_Z 仅 2 个已知正主机，混合 D_G 有 19 个，D_M 只有正主机。D_M 的零 FPR 缺负类分母。DoH 外部链路如不可见明文查询名，不能直接采用该观测条件。抽取中的统计符号以 PDF 表头为准。
- 研究谱系　doi:10.1145/3830454.3832620。数据谱系　graphtunnel-campus-mix

## EV-20261207-0705

**CLM-0705** · verified · supports · direct · [[03-paper-notes/2026-TON-Learning_Invariant_Website_Fingerprints_Across_Heterogeneous_Encrypted_Proxy_Environments|主笔记]] · 原文（本地存档） PDF 第 13–14 页，§V-D，Table VI 与正文

X-EPRINT 在 CE-450×6 的目标环境完全留出实验中报告平均 F1 0.783，较该实验最强对照高 16.2%。

- 任务与数据　跨浏览器和代理的网站访问识别及隐私评估。CE-450×6
- 观测位置与单位　加密代理客户端与代理服务器之间的链路，真值构建辅以代理日志。 / 一次网站访问的加密流量样本
- 输入与划分　加密流的可观测形态及辅助连接归属，训练支持按浏览器和代理环境分组。 / 450 个网站、六种浏览器×代理组合，每站每环境 50 次，共 135,000 个计划/采集样本。目标已知分零样本与目标每站少样本。目标未知按环境留一，源环境用于训练，评估另有监控集合与背景网站划分。
- 指标与边界　平均 F1。六种环境只覆盖作者测试的浏览器和代理实现。开放识别段 §V-C.2 写明按目标环境在相应测试集上选择门限，需在外推时另做独立校准。辅助代理日志用于真值和采集核对，评估时应说明其在每个阶段是否可见。表结果刻画网站访问，不能代替客户设备识别或 Tor 双侧流配对。
- 研究谱系　doi:10.1109/ton.2026.3753582。数据谱系　ce-450x6

## EV-20261207-0706

**CLM-0706** · verified · supports · direct · [[03-paper-notes/2026-CCS-Large-Scale_Measurement_and_Real-World_Mitigation_of_Web_Browser_Fingerprinting_in_the_Wild|主笔记]] · [[00-inbox/PDFs/2026-CCS-Large-Scale_Measurement_and_Real-World_Mitigation_of_Web_Browser_Fingerprinting_in_the_Wild.pdf#page=9|原文]] PDF 第 9 页，§4.2，Fig. 4

按 Firefox 发布遥测和 Fingerprint Pro 模型，Firefox 143 对应防护把截面唯一客户端比例从约 75% 降至 46%。

- 任务与数据　浏览器指纹唯一性测量与防护评估。近 2500 万 Firefox Release 客户端的遥测
- 观测位置与单位　Firefox Release 中经政策约束的浏览器遥测，分操作系统分析。 / 浏览器客户端及按相同指纹划分的群组
- 输入与划分　133 项特征对应的 708 项浏览器测量，评估按三个商业指纹服务的模型计算。 / 2026-03-25 至 2026-04-16 的遥测周期。比较不同样本规模、OS 分层及防护阶段，保持同一人口基础做反事实对照。
- 指标与边界　唯一比例。每个设备在截面上唯一与跨时间还能被同一身份持续关联是两个待测量的问题。群组分布受遥测覆盖、OS 和人口规模影响，商业指纹模型是复现近似。Firefox 143 的 46% 与后续累积阶段的 44% 应按阶段引用。原始逐用户遥测的公开可用性未经确认。
- 研究谱系　doi:10.1145/3830454.3846585。数据谱系　firefox-release-telemetry-2026-03

## EV-20261207-0707

**CLM-0707** · verified · supports · direct · [[03-paper-notes/2026-CCS-sPAR__(Somewhat)Practical_Anonymous_Router|主笔记]] · [[00-inbox/PDFs/2026-CCS-sPAR__(Somewhat)Practical_Anonymous_Router.pdf#page=12|原文]] PDF 第 12 页，§5.1，Table 5

sPAR Table 5 在当前 TFHE 后端对 20/100 客户端测得每轮 251.7/6087.9 秒，13.1/318.9 秒为换用 GPU 自举算子的投影值。

- 任务与数据　单不可信路由的匿名批处理通信。C++/TFHE 原型基准，20–100 客户端
- 观测位置与单位　不可信路由侧处理每轮密文，客户端分别观测自身消息与协议定义的输出。 / 一轮匿名消息批次和其中的客户端消息
- 输入与划分　客户端加密消息、该轮随机性与一次性多方初始化生成的上下文。 / 原型对 20、40、60、80、100 客户端分别测执行时间。GPU 项依公开算子性能投影。
- 指标与边界　每轮延迟。原型与 GPU 投影使用不同证据类型，需成对报告两列。匿名性受论文密码和参与模型约束。现有原型不能直接说明在线路由的吞吐、丢包容错或交互体验，客户端离线情形作为扩展讨论。作者仓库 README 说明当前默认参数与论文原版不同，复核应切到文章参数配置。
- 研究谱系　doi:10.1145/3830454.3846728。数据谱系　spar-tfhe-benchmark

## EV-20261207-0708

**CLM-0708** · verified · supports · direct · [[03-paper-notes/2026-TIFS-OceanWhisper__A_Covert_Communication_Scheme_for_Time-Varying_Underwater_Acoustic_Channels|主笔记]] · 原文（本地存档） PDF 第 12 页，§V-A，Table III

OceanWhisper 在 Table III 的 Rayleigh 仿真消融中报告索引认证使替换检测率由 0.503 增为 1.000，替换评价使用 300 次独立试次。

- 任务与数据　水声信道通信可靠性与可观测性评估。Table III，Rayleigh 仿真，索引替换 300 次
- 观测位置与单位　非均匀水听器阵列的接收端与文内定义的监听检测器。 / 模拟信道实现下的通信块与检测决策
- 输入与划分　水听器阵列的时变观测、测量衰落条件和信道状态估计。 / 用两个海域实测条件构造 Rician 和 Rayleigh 衰落评估，Monte Carlo 试次独立生成。替换索引验证另用 300 次独立试次。
- 指标与边界　索引替换检测率。海域数据用于表征传播条件，后续独立仿真不能算作同数量的海试。所测监听检测器的 ROC 只支撑给定信道与检测器范围。观测单位是物理层码块，与网络层 flow 及 TLS/QUIC 流量分类的 FPR 无可比性。
- 研究谱系　doi:10.1109/tifs.2026.3750752。数据谱系　yellow-sea-south-china-sea-acoustic-scenarios

## EV-20261207-0709

**CLM-0709** · verified · supports · direct · [[03-paper-notes/2026-CCS-Brewing_Under_Pressure__More_Realistic_Tor_Flow_Correlation_Considering_Low_FPRs|主笔记]] · 原文（本地存档） PDF 第 9 页，§7.2，Fig. 7(a)

ESPRESSO 在 GTTCorr-All 的 ROC 上于候选对 FPR 10⁻⁵ 处报告 TPR 0.660（阈值协议）和 0.880（MLP 协议），该测试入口侧为转换轨迹。

- 任务与数据　Tor 双侧流关联隐私风险评估。Correlated GTT23、Correlated CellFlow、DeepCoFFEA 既有基准
- 观测位置与单位　Tor 入口侧和出口侧的双侧观测。GTTCorr-All 的出口是实测，配对入口由 CellShift 转换。CellFlow-All-GT 包含双侧实测真值。 / 入口轨迹与出口轨迹构成的候选对
- 输入与划分　双侧 Tor cell 方向与时间表征，以及用于实验配对的参考真值。 / GTTCorr-All 从 GTT23 第 1–13 周构造 10,000 训练实例与 9,000 测试实例。CellFlow 独立双侧对用于转换误差校核与跨采集偏移评估，另外控制观测预算和正对基率。
- 指标与边界　TPR。§7.2 的低 FPR 点来自 ROC 扫描，属于转换配对主语料上的描述性工作点。跨网络实验、CellFlow 双侧真实真值与同域结果必须分引用。候选对的负例依赖同批轨迹，样本量大并不自动等于独立主体多。不同论文的 FPR 和吞吐量只有在候选构造、两侧可见性及计时环节一致时才能横比。
- 研究谱系　doi:10.1145/3830454.3846708。数据谱系　gtt23、gtt23-cellshift-derived

## EV-20261207-0710

**CLM-0710** · verified · supports · direct · [[03-paper-notes/2026-CCS-Evaluating_Practical_Enumeration_and_Blocking_Attacks_on_the_Snowflake_Circumvention_System|主笔记]] · 原文（本地存档） PDF 第 1–2、4 页，摘要和测量区间

Snowflake 论文在 2025 年 5–6 月 48 天有界测量中累计观测到超过 21,000 个代理 IP，涉及近 1,000 个 AS。

- 任务与数据　审查规避基础设施的隐私和可达性评估。受限测量，2025-05-08 至 2025-06-24
- 观测位置与单位　作者受限线上测量与受控仿真。真实用户的连通变化主要由独立模拟评价。 / 48 天内去重的代理 IP 与 AS
- 输入与划分　有界测量下的代理可见性汇总与仿真中的周转、会话和会合统计。 / 48 天纵向测量描述累积暴露和周转。用独立仿真比较条件变化与缓解措施，不把仿真失败率视作真实用户事故。
- 指标与边界　累计唯一代理 IP。真实测量只覆盖指定时段的部分代理，仿真中客户端的重试与成功依赖会合模型，Tranco 代表域名集合而非实际用户业务样本。本次保存题录解析与防护、可达性证据，正文章节按原始 PDF 定位。
- 研究谱系　doi:10.1145/3830454.3846627。数据谱系　snowflake-2025-05-06-bounded-measurement

## EV-20261207-0711

**CLM-0711** · verified · supports · direct · [[03-paper-notes/2026-CCS-PhantomChannel__A_Parasitic_Covert_Channel_via_a_Parsing-Boundary_Blind_Spot_in_BLE_Link-Layer_Traffic|主笔记]] · 原文（本地存档） PDF 第 9 页，§6.1–6.2，Tables 1–2

PhantomChannel 在受控实验中分别比较发射端实现（表 1）及五个 BLE 对端的兼容性（表 2）。

- 任务与数据　BLE 物理发射与解码日志的监测差异评估。实验室 BLE 无线观测与五个对端的受控兼容性试验
- 观测位置与单位　原始无线侧可观测量与常用 BLE 解码器呈现的合法分组视图并排比较。 / BLE 广播或连接场景中的受控观测事件
- 输入与划分　作者受控实验的无线发射和对应的解析器输出；威胁模型要求事先控制发射端底层固件或射频。 / §6 分开广告和连接态，在可获得硬件、对端设备和测量条件下检验兼容性与防护可观察性。
- 指标与边界　兼容性试验规模。作者明确所述现象以发射端底层权限为前提，商业封闭控制器的可迁移性仍受约束。五个对端是实验范围。笔记聚焦防护、观察差和标签口径，全文出处见原文。
- 研究谱系　doi:10.1145/3830454.3846684。数据谱系　phantomchannel-ble-testbed

## EV-20261207-0712

**CLM-0712** · verified · supports · direct · [[03-paper-notes/2026-CCS-Recovering_Process_Variables_from_Industrial_Network_Traffic_via_Search-Based_Optimization|主笔记]] · 原文（本地存档） PDF 第 11 页，§4.2，Table 4

PVParser Table 4 在明文 SWaT/WADI、35 分钟训练窗及 historian 确认规则下，字段 F1 分别为 0.9859 和 0.9630。

- 任务与数据　工控明文流量的过程变量暴露测量。SWaT 与 WADI 明文子任务，Table 4
- 观测位置与单位　工控监控—控制链路的未加密流量，结合授权 historian 历史记录。 / 设备周期通信路径和与一个历史过程变量对应的字段
- 输入与划分　已采工业流量、过程变量时序记录与参考架构/控制周期信息。 / SCADA-N 有外部轮询周期真值。SWaT/WADI 主要对照 35 分钟训练切片、跨 PCAP 一致性和 historian 数值条件下的人工确认。
- 指标与边界　PV 字段 F1。SWaT/WADI 真值是基于 historian 的人工验证，文中明示缺公开的 PV–字段对应表。数字依赖所测网络、变量种类和配对条件。方法对加密负载、缺 historian、协议不同或结构不稳定的网络适用性有限（§6）。
- 研究谱系　doi:10.1145/3830454.3846584。数据谱系　swat、wadi

## EV-20261207-0713

**CLM-0713** · verified · supports · direct · [[03-paper-notes/2026-CCS-When_Tracking_Learns__Learning-Based_Browser_Fingerprinting_Under_Anti-Fingerprinting_Defenses|主笔记]] · 原文（本地存档） PDF 第 6 页，Fig. 4 与正文明细

LearnedFP 在 Fig. 4 的匹配跨期对照及 1,022 设备图库上报告 Top-1 12.59%，DRAWNAPART 为 4.44%。

- 任务与数据　隐私防护下的浏览器设备重识别评估。LearnedFP 跨期匹配对照，1,022 台设备图库、270 台回访设备、匹配采集窗 11.5 秒
- 观测位置与单位　浏览器脚本可观察的画布输出与作者的众包访问标签。浏览器防护差异来自另设的实验室配置。 / 回访查询设备，图库规模另列
- 输入与划分　浏览器渲染观察、访问轮次和匹配身份参考，实验另测试 Web Audio。 / 训练和评估按设备/访问事件区分，分别检查跨轮回访、训练外设备和同轮冷启动。以匹配场景对照 DRAWNAPART，防护实验每配置仅五实例。
- 指标与边界　Top-1 设备重识别率（%）。浏览器和设备一致性过滤可能排除漂移最剧烈的回访，也可能保留外观相近的换机样本。实验室每防护配置只有五实例。Top-k 不是二分类 FPR，也不是 Firefox 测量中的人群唯一性。不同随机基准随图库规模变化。
- 研究谱系　doi:10.1145/3830454.3846587。数据谱系　learnedfp-crowdsourced-longitudinal

## EV-20261207-0714

**CLM-0714** · verified · supports · direct · [[03-paper-notes/2026-TIFS-IPv6_Address_Correlation_Attacks_on_Encrypted_Traffic_via_Self-Supervised_Contrastive_Learning|主笔记]] · 原文（本地存档） PDF 第 9–10 页，§VI-A–B，Tables V–VI

6Falcon 在 D1 取 100 个标注 IPv6 地址适配、D5 测试时报告地址对 Recall 0.9134、F1 0.9201，真值依赖既有可标注子集。

- 任务与数据　IPv6 地址轮换的隐私与可关联性评价。作者复用的 IPv6 流量语料 D1–D5，2,492 用户、5,359 有标签地址
- 观测位置与单位　既有语料中的被动网络测量。文内 HTTP 或 TLS 持久标识只用于参考标注。 / IPv6 临时地址候选对，标签为是否属于同一用户
- 输入与划分　TLS 加密流量的可观测行为，按临时地址或跨期样本归并。明文 HTTP 与 TLS 会话标识承担真值构造角色。 / 有监督方法用 D1–D3 训练，D4 验证，D5 测试；自监督管道在 D1 取有限标注做适配，D2–D5 用于留期评估。预训练语料访问见 §VI-A。
- 指标与边界　Recall 与 F1。标签只覆盖观测地址的 0.92%，70% 源于 HTTP cookie、30% 来自 TLS 会话标识。此覆盖本身会选择可持续观察的用户群。验证这些去标识情形应区分时间留出、设备或主体留出、真实 ECH 部署效果和文内模拟。
- 研究谱系　doi:10.1109/tifs.2026.3757544。数据谱系　ipv6-5-temporal-subsets

## EV-20261228-0801-F

**CLM-0801** · verified · supports · direct · [[03-paper-notes/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification|主笔记]] · [[00-inbox/PDFs/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification.pdf#page=9|原文]] PDF 第9–10页，表 4–5，ET-BERT 行，TLS-120 → 冻结 → AC / F1

冻结，按包 17.5 / 10.2，按流 10.9 / 6.7（%）。

- 任务与数据　TLS-120 包分类。CSTNET-TLS1.3 的 TLS-120 子任务
- 观测位置与单位　捕获 TCP 流 / 包；划分按包或按流
- 输入与划分　ET-BERT 原始单包输入，冻结 / 同一训练状态下比较 per-packet 和 per-flow
- 指标与边界　accuracy / macro-F1（%）。仅限 TLS-120 的 ET-BERT 行。按流划分时仍预测单包。
- 研究谱系　sweet-danger-2025。数据谱系　cstnet-tls13

## EV-20261228-0801-U

**CLM-0801** · verified · supports · direct · [[03-paper-notes/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification|主笔记]] · [[00-inbox/PDFs/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification.pdf#page=9|原文]] PDF 第9–10页，表 4–5，ET-BERT 行，TLS-120 → 未冻结 → AC / F1

未冻结，按包 97.4 / 96.8，按流 28.0 / 21.5（%）。

- 任务与数据　TLS-120 包分类。CSTNET-TLS1.3 的 TLS-120 子任务
- 观测位置与单位　捕获 TCP 流 / 包；划分按包或按流
- 输入与划分　ET-BERT 原始单包输入，未冻结 / 同一训练状态下比较 per-packet 和 per-flow
- 指标与边界　accuracy / macro-F1（%）。仅限 TLS-120 的 ET-BERT 行。按流划分时仍预测单包。
- 研究谱系　sweet-danger-2025。数据谱系　cstnet-tls13

## EV-20261228-0802-A

**CLM-0802** · verified · supports · direct · [[03-paper-notes/2025-CCS-MM4flow__A_Pre-trained_Multi-modal_Model_for_Versatile_Network_Traffic_Analysis|主笔记]] · [[00-inbox/PDFs/2025-CCS-MM4flow__A_Pre-trained_Multi-modal_Model_for_Versatile_Network_Traffic_Analysis.pdf#page=12|原文]] PDF 第12页，表 3，SFT 两个单视图，DataCon2021-p2

DataCon2021-p2，包长 0.8999，字节 0.0125。

- 任务与数据　隧道网站识别。DataCon2021-p2
- 观测位置与单位　作者数据的流量观测 / flow
- 输入与划分　包长序列或论文的输入字节流，另有融合 / 各任务论文划分，SFT 单视图对照
- 指标与边界　macro-F1。仅比较本条件下的方向。单格可支持局部方向，反例可排除全称外推。无显著性推断。
- 研究谱系　mm4flow-ccs-2025。数据谱系　datacon2021-p2
- 反向证据　[[#EV-20261228-0802-B]]

## EV-20261228-0802-B

**CLM-0802** · verified · challenges · direct · [[03-paper-notes/2025-CCS-MM4flow__A_Pre-trained_Multi-modal_Model_for_Versatile_Network_Traffic_Analysis|主笔记]] · [[00-inbox/PDFs/2025-CCS-MM4flow__A_Pre-trained_Multi-modal_Model_for_Versatile_Network_Traffic_Analysis.pdf#page=12|原文]] PDF 第12页，表 3，SFT 两个单视图，Browser

Browser，包长 0.8580，字节 0.9903。

- 任务与数据　浏览器分类。Browser
- 观测位置与单位　作者数据的流量观测 / flow
- 输入与划分　包长序列或论文的输入字节流，另有融合 / 各任务论文划分，SFT 单视图对照
- 指标与边界　macro-F1。仅比较本条件下的方向。单格可支持局部方向，反例可排除全称外推。无显著性推断。
- 研究谱系　mm4flow-ccs-2025。数据谱系　browser
- 反向证据　[[#EV-20261228-0802-A]]

## EV-20261228-0803-A

**CLM-0803** · verified · supports · direct · [[03-paper-notes/2025-NIPS-Self-Supervised_Learning_of_Graph_Representations_for_Network_Intrusion_Detection|主笔记]] · [[00-inbox/PDFs/2025-NIPS-Self-Supervised_Learning_of_Graph_Representations_for_Network_Intrusion_Detection.pdf#page=9|原文]] PDF 第9页，表 3，GraphIDS 和 Anomal-E，CSE-CIC-IDS2018 v3

CSE-CIC-IDS2018 v3，0.8819 对 0.2555。

- 任务与数据　流级入侵检测。CSE-CIC-IDS2018 v3
- 观测位置与单位　流级记录 / NetFlow 流
- 输入与划分　NetFlow 特征及图结构 / 各版本自身划分；带标签验证选型/阈值
- 指标与边界　PR-AUC 均值。仅比较本条件下的方向。单格可支持局部方向，反例可排除全称外推。无显著性推断。
- 研究谱系　graphids-2025。数据谱系　cse-cic-ids2018、nf-cse-cic-ids2018-v3
- 反向证据　[[#EV-20261228-0803-B]]

## EV-20261228-0803-B

**CLM-0803** · verified · challenges · direct · [[03-paper-notes/2025-NIPS-Self-Supervised_Learning_of_Graph_Representations_for_Network_Intrusion_Detection|主笔记]] · [[00-inbox/PDFs/2025-NIPS-Self-Supervised_Learning_of_Graph_Representations_for_Network_Intrusion_Detection.pdf#page=9|原文]] PDF 第9页，表 3，GraphIDS 和 Anomal-E，CSE-CIC-IDS2018 v2

CSE-CIC-IDS2018 v2，0.9201 对 0.9287。

- 任务与数据　流级入侵检测。CSE-CIC-IDS2018 v2
- 观测位置与单位　流级记录 / NetFlow 流
- 输入与划分　NetFlow 特征及图结构 / 各版本自身划分；带标签验证选型/阈值
- 指标与边界　PR-AUC 均值。仅比较本条件下的方向。单格可支持局部方向，反例可排除全称外推。无显著性推断。
- 研究谱系　graphids-2025。数据谱系　cse-cic-ids2018、nf-cse-cic-ids2018-v2
- 反向证据　[[#EV-20261228-0803-A]]

## EV-20261228-0804-A

**CLM-0804** · verified · supports · direct · [[03-paper-notes/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions|主笔记]] · [[00-inbox/PDFs/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions.pdf#page=15|原文]] PDF 第15页，表 IV，Residual 与 Residual + calib.，NestTor，SS 留出

NestTor，SS 留出，90.37%→97.77%。

- 任务与数据　留一代理的目标校准。NestTor，SS 留出
- 观测位置与单位　单一被动观测点 / 完整双向 TCP 流
- 输入与划分　目标 Pure Proxy 参考、源标签；不用目标 ToP 标签 / 留一代理；目标参考/测试隔离见原文
- 指标与边界　二类 macro-F1。仅比较本条件下的方向。单格可支持局部方向，反例可排除全称外推。无显著性推断。
- 研究谱系　nesttor-tnsm-2026。数据谱系　nesttor-confirmatory
- 反向证据　[[#EV-20261228-0804-B]]

## EV-20261228-0804-B

**CLM-0804** · verified · challenges · direct · [[03-paper-notes/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions|主笔记]] · [[00-inbox/PDFs/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions.pdf#page=15|原文]] PDF 第15页，表 IV，Residual 与 Residual + calib.，NestTor，Trojan 留出

NestTor，Trojan 留出，97.24%→93.60%。

- 任务与数据　留一代理的目标校准。NestTor，Trojan 留出
- 观测位置与单位　单一被动观测点 / 完整双向 TCP 流
- 输入与划分　目标 Pure Proxy 参考、源标签；不用目标 ToP 标签 / 留一代理；目标参考/测试隔离见原文
- 指标与边界　二类 macro-F1。仅比较本条件下的方向。单格可支持局部方向，反例可排除全称外推。无显著性推断。
- 研究谱系　nesttor-tnsm-2026。数据谱系　nesttor-confirmatory
- 反向证据　[[#EV-20261228-0804-A]]

## EV-20261228-0805

**CLM-0805** · verified · supports · direct · [[03-paper-notes/2026-TON-FlowETC__Behavioral_Modeling_and_Adaptive_Decision_for_Encrypted_Traffic_Classification|主笔记]] · [[00-inbox/PDFs/2026-TON-FlowETC__Behavioral_Modeling_and_Adaptive_Decision_for_Encrypted_Traffic_Classification.pdf#page=16|原文]] PDF 第16页，§V-G，表 VIII

三个设置的 UB-FPR 依次为 4.6%、0.9%、0.6%。

- 任务与数据　校园流量误接收估计。校园部署未标注背景
- 观测位置与单位　论文校园网络采集点 / 未标注流
- 输入与划分　行为特征与类条件决策 / 校园部署观测，依次报告三个参数设置
- 指标与边界　UB-FPR。未标注流可能含已知类。锚点召回和该比例不可拼成有完整真值的 ROC。
- 研究谱系　doi:10.1109/ton.2026.3757888。数据谱系　flowetc-campus

## EV-20261228-0806

**CLM-0806** · verified · supports · direct · [[03-paper-notes/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification|主笔记]] · [[00-inbox/PDFs/2025-SIGCOMM-The_Sweet_Danger_of_Sugar_Debunking_Representation_Learning_for_Encrypted_Traffic_Classification.pdf#page=10|原文]] PDF 第10页，表 6，Per-packet Split 前三行，AC 列

原始 97.4%，仅测试处理 19.5%，训练及测试均处理 52.2%。

- 任务与数据　TLS-120 包分类。CSTNET-TLS1.3 的 TLS-120 子任务
- 观测位置与单位　捕获 TCP 流 / TLS-120 单包预测，按包划分
- 输入与划分　序列号、确认号、时间戳干预 / 按包划分，未冻结
- 指标与边界　accuracy。推理扰动与重新学习区分。未同时验证跨设备或跨环境泛化。
- 研究谱系　sweet-danger-2025。数据谱系　cstnet-tls13

## EV-20261228-0807

**CLM-0807** · verified · supports · direct · [[03-paper-notes/2025-ESA-MET-LLM__Enhancing_Large_Language_Models_for_Malicious_Encrypted_Traffic_Detection|主笔记]] · [[00-inbox/PDFs/2025-ESA-MET-LLM__Enhancing_Large_Language_Models_for_Malicious_Encrypted_Traffic_Detection.pdf#page=11|原文]] PDF 第11页，表 4，Standard BPE / Our Traffic Embedding

F1 0.8839 / 0.9610，长度 2847 / 1247。

- 任务与数据　恶意加密流量检测。CSTNET 2023
- 观测位置与单位　论文捕获样本 / 分类样本
- 输入与划分　本文分段并保留字段语义的流量表示 / 表 4 的两种编码对照，未据此认定两者有效输入预算相同
- 指标与边界　F1 与 token 数量。同任务两种编码，无法分离截断、输入覆盖率和编码机制。
- 研究谱系　met-llm。数据谱系　met-llm-eval
<!-- knowledge-index:end -->
