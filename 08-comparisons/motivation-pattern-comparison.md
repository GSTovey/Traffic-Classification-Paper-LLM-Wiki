---
type: comparison
name: motivation-pattern-comparison
created: "2026-06-01"
updated: "2026-12-07"
---

# 研究动机模式横向对比表

> 本表横向比较知识库中不同论文的**问题发现方式**、**Gap 类型**、**科学假设**和**验证方式**，用于：
> 1. 发现不同研究方向的动机形成模式差异
> 2. 为自己的论文选题和动机构建提供参考
> 3. 识别哪些动机模式在顶会论文中更常见

---

## 1. 动机模式总览

| 论文 | 年份 | 方向 | 动机类型 | 问题发现路径 | Gap 类型 | 核心科学假设 | 假设验证方式 | 证据强度 |
|---|---:|---|---|---|---|---|---|---|
| Flowprint | 2020 | 移动应用指纹 | 需求驱动 + 攻击驱动 | BYOD 企业安全需求 → TLS 加密致 DPI 失效 → 监督方法无法覆盖未知应用 → 四象限空白（加密+无监督） | 方法论缺失 + 能力缺失 | 目的地时间相关性可作为应用指纹，无需先验知识即可识别已知+检测未知应用 | 主实验 (89.2% acc) + 未见应用检测 (93.5% precision) | 论文明确证明 |
| Deep Fingerprinting | 2018 | 网站指纹攻击 | 技术驱动 + 防御危机驱动 | WF 攻击依赖手工特征 → 轻量防御 (WTF-PAD/W-T) 被认为即将部署 → 已有 DL 方法 (AWF/SDAE) 架构过浅未能超越传统方法 | 方法论缺失 + 跨域迁移 Gap | 专为 WF 设计的深层 CNN（借鉴 VGG/ResNet）可以突破 WTF-PAD 防御 | 主实验 (98.3% 无防御) + WTF-PAD 攻破 (90.7%) + 消融实验证明架构各组件贡献 | 论文明确证明 |
| ET-BERT | 2022 | 加密流量分类 | 技术驱动 + 性能瓶颈驱动 | 加密普及致 DPI 失效 → 四代方法各有局限 → NLP-流量结构类比 + 密码非完美随机的理论基础 | 性能瓶颈 + 理论缺陷 | H1: 字节级依赖可被 Transformer 自注意力捕获; H2: BURST 结构编码类别区分性传输模式; H3: Datagram2Token 有效转换原始字节 | 主实验 (F1 98.9%) + 消融 (MBM/SBP 贡献) + 密码随机性分析 | 部分支撑（原实验支撑，但 Sweet Danger/MM4flow 后续提出数据泄漏和 tokenization 缺陷挑战） |
| ASNet | 2025 | 加密流量分类 | 技术驱动 + 性能瓶颈驱动 | BERT 直接处理流量数据会破坏 word sense（如 "xde" 被拆分为子词）→ 现有方法隐式分类导致特征区分度不足 → 从 word-level 和 packet-level 两个语义层面分析问题 | 方法论缺陷 + 性能瓶颈 | H1: 参数无关的 WSA 可使 BERT 快速适应流量数据并保持完整 word sense; H2: CSS 通过任务感知 prompt 在不同类别语义空间独立学习可增强特征区分度 | 主实验（5 数据集 7 任务 SOTA）+ 消融（WSA/CSS 各自贡献）+ 可视化实验 | 论文明确证明（无需预训练即达 SOTA） |
| TrafficGPT | 2024 | 流量分类与生成 | 技术驱动 + 需求驱动 | 现有预训练模型面临 token 长度限制（512）→ 不足以覆盖真实流量分析需求 → 生成任务中单包 token 可超 512 → 需要突破长度限制的统一框架 | 能力缺失 + 场景缺失 | H1: 线性注意力可替代二次自注意力扩展至 12K token; H2: 可逆 tokenization 可实现 pcap 完整重建; H3: 自回归预训练可同时支持分类和生成 | 主实验（分类 Macro F1 +2%）+ 生成评估（JS 散度 + F1≈0.5 判别）+ token 长度扩展验证 | 论文明确证明 |
| Multi-ARCL | 2025 | 加密流量分类（持续学习） | 现象驱动 + 需求驱动 | 应用市场频繁下架应用（百万级/年）→ "静默应用"加速模型稳定性衰减 → 现有持续学习忽略遗忘能力 → 需要同时学习新知识和遗忘静默应用 | 场景缺失 + 方法论缺陷 | H1: 静默应用的神经元会干扰活跃/新应用分类; H2: 自适应 relay 机制可选择性消除静默神经元; H3: 多模态表示（payload + 统计特征）可提升分类鲁棒性 | 主实验（NJUPT2023 +8.64%）+ 静默应用影响分析 + 稳定性-可塑性权衡实验 | 论文明确证明 |
| NetMamba | 2024 | 加密流量分类 | 技术驱动 + 性能瓶颈驱动 | Transformer 二次复杂度不适合实时在线分类 → 现有流量表征丢弃重要字节信息且保留偏差 → 跨域迁移：Mamba (SSM) 在 NLP/CV 成功 → 流量是天然序列数据 | 性能瓶颈 + 方法论缺陷 | H1: 线性复杂度 SSM 可替代 Transformer 实现实时分类; H2: 单向 Mamba 架构最适合网络流量的序列特性; H3: stride 序列表征可同时保留 header 和 payload 信息 | 主实验（6 数据集 90%+ 准确率）+ 推理效率（60x 加速）+ few-shot 实验 + 消融实验 | 论文明确证明 |
| NetMamba+ | 2026 | 加密流量分类 | 技术驱动 + 性能瓶颈驱动 | NetMamba 仅用单模态 → 现有方法忽略长尾分布 → 需要多模态表征 + 长尾感知微调 + Flash Attention 进一步提升效率和准确率 | 性能瓶颈 + 场景缺失 | H1: Mamba + Flash Attention 双骨干可兼顾效率和准确率; H2: 多模态表征（byte stride + packet size + interval）比单模态更全面; H3: 标签分布感知微调 (LDA loss) 可缓解长尾分布问题 | 主实验（F1 最高提升 6.44%）+ 在线系统（261.87 Mb/s）+ OOD 实验（AUROC >94%）+ 消融实验 | 论文明确证明 |
| TrafficMoE | 2026 | 加密流量分类 | 技术驱动 + 需求驱动 | 现有框架依赖静态同质流水线 → 统一参数共享和静态融合策略将协议信号与加密噪声混淆 → 加密流量本质是异质的（header 确定性 vs payload 随机性） | 方法论缺陷 + 理论缺陷 | H1: 双分支稀疏 MoE 可解耦 header 和 payload 的异质建模; H2: 不确定性感知过滤可量化 token 可靠性并抑制高方差表示; H3: 路由引导的条件聚合可动态适配流量上下文 | 主实验（6 数据集 SOTA）+ 消融实验（DFA 三组件各自贡献）+ 专家利用率分析 | 论文明确证明 |
| STAR | 2026 | 网站指纹（零样本） | 技术驱动 + 需求驱动 | 现有 WF 依赖监督学习 + 特定网站标注 → 流量漂移需频繁重训 → 无法处理未见网站 → 跨模态检索范式在其他领域成功 | 能力缺失 + 场景缺失 | H1: 加密流量 trace 与语义逻辑 profile 之间存在内在对齐关系; H2: 双编码器 + 对比学习可学习跨模态联合嵌入空间; H3: 零样本检索可替代传统分类实现 WF | 主实验（1,600 未见网站 87.9% top-1）+ 开世界实验（AUC 0.963）+ Tip-Adapter 少样本增强 + 对齐锚点分析 | 论文明确证明 |
| BiasSeeker (Bias in the Shadows) | 2026 | 加密流量分类（鲁棒性） | 评估驱动 + 文献驱动 | 预训练模型 shortcut learning 问题 → 现有方法依赖模型特定解释技术或专家知识 → 缺乏模型无关、数据驱动的 shortcut 检测方案 | 评估不足 + 方法论缺陷 | H1: 原始二进制流量的统计相关性分析可检测数据集特定 shortcut; H2: shortcut 特征应系统分类而非一刀切移除; H3: 数据集特定诊断比通用规则更有效 | 19 个公开数据集 + 3 个 NTC 任务 + shortcut 分类与验证策略 + 特征遮蔽实验 | 论文明确证明 |
| [[03-paper-notes/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions\|NestTor (TNSM 2026)]] | 2026 | ToP 检测 | 观察条件变化 + 目标分解 | 代理变换破坏 cell 对齐 → 识别代理不等于识别内层 Tor → 四类负样本和独立边界 | 观察条件/目标结构/评估协议缺口 | 高层交互行为跨代理保留；两个条件应分别学习 | 147 候选审计、等表示等 RF 总预算结构对照、later/背景/重分段 | 本文协议内实证支持，跨分布仍退化 |

> **动机类型**：现象驱动 / 文献驱动 / 技术驱动 / 需求驱动 / 攻击驱动 / 评估驱动
>
> **Gap 类型**：矛盾证据 / 性能瓶颈 / 理论缺陷 / 场景缺失 / 评估不足
>
> **证据强度**：论文明确证明 / 论文声称 / 合理推断

---

## 2. 按研究方向的动机模式分布

### 2.1 加密流量分类

| 论文 | 动机起点 | 转化为科学问题的方式 | 核心假设 |
|---|---|---|---|
| ET-BERT | 四代方法各有局限，Tor 上 F1 仅 43.45% | NLP-流量结构类比（词→token，句→BURST，文档→flow）+ 密码非完美随机的理论基础 | 字节级依赖可通过 Transformer 自注意力捕获 |
| ASNet | BERT 直接处理流量会破坏 word sense（"xde" 被拆为子词）；隐式分类导致特征区分度不足 | 从 word-level（字节级语义完整性和 packet-level（类别语义空间分离）两个层面系统分析问题 | 参数无关的 WSA 可保持 word sense；CSS 通过 prompt 在不同类别语义空间独立学习 |
| NetMamba | Transformer 二次复杂度不适合实时在线分类；现有流量表征丢弃重要字节信息且保留偏差 | 跨域迁移：Mamba (SSM) 在 NLP/CV 的成功 → 流量是天然序列数据 → 线性复杂度 SSM 可替代 Transformer | 单向 Mamba 架构（无需多方向扫描）最适合网络流量的序列特性 |
| MIETT | 现有方法聚焦 token 级关系，但加密流量 token 语义信息有限；packet 间交互比 token 内部结构更重要 | 多实例学习类比：NLP 中 bag-of-words → 流量中 bag-of-packets → 每个 packet 作为独立实例 | Two-Level Attention 可同时捕获 token 级和 packet 级关系 |
| TraGe | 现有预训练模型使用 CV/NLP 任务，未考虑 header-payload 结构差异；均匀处理会破坏 header 协议字段连续性 | 从网络协议结构出发：header 字节连续 vs payload 字节不连续 → 需要差异化预训练 | 差异化预训练（MLM-FM for header + MLM-RM for payload）比统一预训练更有效 |
| NetMamba | Transformer 二次复杂度不适合实时在线分类；现有流量表征丢弃重要字节信息且保留偏差 | 跨域迁移：Mamba (SSM) 在 NLP/CV 的成功 → 流量是天然序列数据 → 线性复杂度 SSM 可替代 Transformer | 单向 Mamba 架构（无需多方向扫描）最适合网络流量的序列特性 |
| NetMamba+ | NetMamba 仅用单模态且忽略长尾分布；多模态表征和长尾感知微调可进一步提升 | 在 NetMamba 基础上引入 Flash Attention 双骨干 + 多模态（byte stride + packet size + interval）+ LDA loss | Mamba + Flash Attention 双骨干 + 多模态融合 + 标签分布感知微调可同时解决效率、表征和长尾三个挑战 |
| TrafficMoE | 现有框架依赖静态同质流水线，统一参数共享将协议信号与加密噪声混淆 | 从加密流量异质性出发：header（确定性协议逻辑）vs payload（高熵随机特征）→ 需要解耦建模 | 双分支稀疏 MoE 解耦 + 不确定性感知过滤 + 路由引导条件聚合 (DFA 范式) |

### 2.2 恶意流量检测

| 论文 | 动机起点 | 转化为科学问题的方式 | 核心假设 |
|---|---|---|---|
|  |  |  |  |

### 2.3 网站指纹（攻防）

| 论文 | 动机起点 | 转化为科学问题的方式 | 核心假设 |
|---|---|---|---|
| Deep Fingerprinting | 传统 WF 攻击依赖手工特征，WTF-PAD/W-T 被认为即将部署 | 跨域迁移：CNN 在图像分类的成功 → 流量 trace 可视为 1D "图像" → 专门设计的深层 CNN 可突破轻量防御 | 深层 CNN 可自动学习比手工特征更强的 WF 特征，包括对防御的鲁棒性 |
| STAR | 现有 WF 依赖监督学习 + 特定网站标注；流量漂移需频繁重训；无法处理未见网站 | 跨域迁移：跨模态检索在其他领域成功 → WF 可重构为流量 trace 到语义逻辑 profile 的跨模态检索 → 零样本替代传统分类 | 加密流量 trace 与语义逻辑 profile 之间存在内在对齐关系（语义泄漏） |

### 2.4 表征学习与基础模型

| 论文 | 动机起点 | 转化为科学问题的方式 | 核心假设 |
|---|---|---|---|
| TrafficGPT | 现有预训练模型（ET-BERT/NetGPT）受限于 512 token 长度；tokenization 不可逆导致无法重建 pcap；生成任务需要更长上下文 | 从 GPT 系列在 NLP 的成功 → 流量也可视为"语言" → 线性注意力可突破长度限制 → 可逆 tokenization 保证完整性 | 线性注意力 GPT 可同时支持流量分类和生成，且 token 长度可扩展至 12K |

### 2.5 少样本 / 开放集 / 鲁棒性

| 论文 | 动机起点 | 转化为科学问题的方式 | 核心假设 |
|---|---|---|---|
| Multi-ARCL | 应用市场百万级应用/年被下架（"静默应用"）→ 现有持续学习只关注学习新知识和保留旧知识，忽略遗忘能力 → 静默应用的神经元干扰活跃/新应用分类 | 从真实应用生态观察出发：应用生命周期 → 静默应用加速模型稳定性衰减 → 需要自适应 relay 机制选择性消除静默神经元 | 自适应 relay + 多模态表示可同时解决稳定性-可塑性困境和存储成本问题 |
| BiasSeeker (Bias in the Shadows) | 预训练模型依赖 shortcut 特征（如 TCP Timestamp）→ 现有方法依赖模型特定解释技术或专家知识 → 缺乏模型无关、数据驱动的检测方案 | 从评估视角出发：shortcut learning 是 NTC 的系统性风险 → 需要在模型训练前检测数据集特定的 shortcut → 统计相关性分析可在原始二进制流量上直接检测 | AMI 统计相关性分析 + 系统化 shortcut 分类 + 类别特定验证策略可在模型训练前诊断数据集质量 |

---

## 3. 跨方向模式观察

> 横向比较不同方向的动机模式差异，提炼规律性发现。

### 3.1 问题发现方式的分布

| 发现方式 | 出现次数 | 典型代表论文                                             | 适用方向      |
| ---- | ---: | -------------------------------------------------- | --------- |
| 现象驱动 |    1 | Multi-ARCL (应用市场下架现象)                              | 持续学习/动态环境 |
| 文献驱动 |    1 | BiasSeeker (shortcut learning 文献综述驱动)                  | 鲁棒性评估/数据集诊断    |
| 技术驱动 |    9 | Deep Fingerprinting (CV→WF), ET-BERT (NLP→Traffic), ASNet (NLP→Traffic), TrafficGPT (GPT→Traffic), NetMamba (SSM→Traffic), NetMamba+ (SSM+Flash Attention→Traffic), TrafficMoE (MoE→Traffic), STAR (跨模态检索→WF), MIETT (多实例学习→Traffic) | 跨域迁移类论文   |
| 需求驱动 |    4 | Flowprint (BYOD 安全运维需求), TrafficGPT (突破 token 长度限制), NetMamba+ (多模态+长尾需求), TrafficMoE (异质性建模需求) | 应用指纹/安全运维/基础模型 |
| 攻击驱动 |    1 | Deep Fingerprinting (WTF-PAD 防御危机)                 | 网站指纹攻防    |
| 评估驱动 |    1 | BiasSeeker (shortcut learning 系统性风险)              | 鲁棒性评估/数据集诊断    |

### 3.2 Gap 类型的分布

| Gap 类型 | 出现次数 | 典型代表论文 | 常见论证方式 |
|---|---:|---|---|
| 矛盾证据 | 0 | — | — |
| 性能瓶颈 | 4 | ET-BERT (PERT 43.45% F1 on Tor), ASNet (现有方法特征区分度不足), NetMamba (Transformer 二次复杂度), NetMamba+ (单模态+长尾分布) | 数据对比+方法局限性枚举 |
| 理论缺陷 | 2 | ET-BERT (监督方法依赖标注数据的理论限制), TrafficMoE (静态同质流水线的理论缺陷) | 理论分析+密码随机性文献引用 |
| 场景缺失 | 5 | Flowprint (加密+无监督的四象限空白), Multi-ARCL (静默应用场景), TrafficGPT (512 token 长度限制), NetMamba+ (长尾分布场景), STAR (未见网站场景) | 场景观察+实际需求论证 |
| 评估不足 | 2 | Deep Fingerprinting (已有 DL 方法架构过浅), BiasSeeker (shortcut learning 缺乏系统性检测) | 跨域架构演进对比 |
| 方法论缺陷 | 4 | ASNet (BERT 子词拆分破坏 word sense), TraGe (统一预训练破坏 header 连续性), NetMamba (现有表征丢弃字节信息), TrafficMoE (统一参数共享混淆信号与噪声) | 数据结构分析+具体案例论证 |
| 能力缺失 | 2 | STAR (现有 WF 无法处理未见网站), TrafficGPT (token 长度限制) | 能力边界分析+实际需求论证 |

### 3.3 假设验证方式的分布

| 验证方式 | 出现次数 | 说明 |
|---|---:|---|
| 主实验直接验证 |  |  |
| 消融实验间接验证 |  |  |
| 理论分析验证 |  |  |
| 案例分析验证 |  |  |
| 跨数据集泛化验证 |  |  |

---

## 4. 对写作的启示

> 基于上述横向比较，提炼可直接用于论文写作的动机构建建议。

1. **技术驱动型动机最常见于顶会**：将已有领域（CV/NLP）的成功模式迁移到流量分析，是构建动机最安全的方式——它同时提供了方法灵感和论证框架（ET-BERT 的 NLP 类比、DF 的 CV 迁移）
2. **需求驱动型动机适合 NDSS/USENIX**：Flowprint 从 BYOD 安全运维的实际需求出发，比纯学术 Gap 更有说服力——安全会议偏好"解决真实问题"的论文
3. **性能瓶颈是最有力的 Gap 证据**：ET-BERT 用 PERT 43.45% 这个具体数字作为"现有方法不行"的铁证，比泛泛说"效果有限"更有冲击力——建议在动机中引入一个"令人震惊的数字"

## 2026-10-26 新入库动机与叙事候选（待审核）

| 论文 | venue/年份 | 动机模式 | 证据位置 |
|---|---|---|---|
| HF-Transformer: A Non-Pretrained Encrypted Network Traffic Classification Model Based on Packet Header Fields | INFOCOM 2026 | 性能/泛化改进 | 摘要/引言，待正文复核 |
| Synecdoche: Efficient and Accurate In-Network Traffic Classification via Direct Packet Sequential Pattern Matching | INFOCOM 2026 | 性能/泛化改进 | 摘要/引言，待正文复核 |
| A Unified Oversampling-Based Imbalance Processing Framework for Network Traffic Anomaly Detection | TDSC 2026 | 性能/泛化改进 | 摘要/引言，待正文复核 |
| Behavioral Evidence-Based Hierarchical Decision Refinement for Encrypted Malicious Traffic Classification in Decentralized Data Circulation | TDSC 2026 | 性能/泛化改进 | 摘要/引言，待正文复核 |
| Drift-Aware Adaptive Website Fingerprinting | TDSC 2026 | 性能/泛化改进 | 摘要/引言，待正文复核 |
| Fooling Multi-Tab Browsing: Few-Shot Website Fingerprinting Attacks and Lightweight Obfuscation Defenses | TDSC 2026 | 性能/泛化改进 | 摘要/引言，待正文复核 |
| GenETC: Dynamic Graph-enhanced Fine-tuning for Encrypted Traffic Classification | TDSC 2026 | 性能/泛化改进 | 摘要/引言，待正文复核 |
| Is the Data Really Noisy? Rethinking Traffic Filtering for Encrypted Traffic Classification | TDSC 2026 | 性能/泛化改进 | 摘要/引言，待正文复核 |
| QuicReflo: Exploiting Multi-Flow Redundancy for Restoration-Free Covert Communication Over QUIC | TDSC 2026 | 新攻击面或通信机制 | 摘要/引言，待正文复核 |
| RearView: Secure Two-Stage Malicious Traffic Identification with Dynamic Relationship Awareness | TDSC 2026 | 新攻击面或通信机制 | 摘要/引言，待正文复核 |
| TridentDNS: Detecting Diverse DNS Tunnels Via Multidimensional Features | TDSC 2026 | 新攻击面或通信机制 | 摘要/引言，待正文复核 |
| InvisiTunnel: Causality-Preserving Covert Communication over DoH through Request Substitution | TIFS 2026 | 新攻击面或通信机制 | 摘要/引言，待正文复核 |
| Two Heads Are Better Than One: Models-to-Model Learning for Encrypted Traffic Analysis | TIFS 2026 | 新攻击面或通信机制 | 摘要/引言，待正文复核 |
| Two Heads Are Not Better Than One: Continual Learning From Multiple Models for Encrypted Traffic Analysis | TIFS 2026 | 新攻击面或通信机制 | 摘要/引言，待正文复核 |
| Encrypted Network Traffic Classification Using Generative and Contrastive Self-Supervised Learning | TON 2026 | 性能/泛化改进 | 摘要/引言，待正文复核 |
| Fighting the Enemy Within: Traffic Semantics-Driven Framework Against Noisy Labels for Robust Traffic Classification | TON 2026 | 性能/泛化改进 | 摘要/引言，待正文复核 |
| KAN-Vis: Efficient and Lightweight Visual Technique for Network Traffic Classification Using Kolmogorov–Arnold Network | TON 2026 | 性能/泛化改进 | 摘要/引言，待正文复核 |
| Making the Best of Both Worlds: Universal Perturbations for Live Black-Box Evasion Against NIDS in Encrypted Traffic | TON 2026 | 新攻击面或通信机制 | 摘要/引言，待正文复核 |
| SRViT: A Robust Online Encrypted Traffic Classification Based on Vision Transformer | TON 2026 | 性能/泛化改进 | 摘要/引言，待正文复核 |
| When Pre-Training Meets Contrast Learning: Few-Shot Encrypted Traffic Classification With Novelty Detection | TON 2026 | 性能/泛化改进 | 摘要/引言，待正文复核 |


## 2026-11-18　L3 论文动机检索

| 论文 | 年份 | 方向 | 动机类型 | 问题发现路径 | Gap 类型 | 核心假设 | 验证 | 证据条件 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [[03-paper-notes/2025-NIPS-Self-Supervised_Learning_of_Graph_Representations_for_Network_Intrusion_Detection\|GraphIDS]] | 2025 | 恶意流量检测 | 目标错位 | 分离训练和检测 → 联合重构 | 目标与评分不一致 | 图关系与共现能为正常流重构增加证据 | T-MAE 和 SimpleAE | 条件化实验，规模和切分待外推 |
| [[03-paper-notes/2025-arXiv-Versatile_yet_Efficient_Network_Traffic_Analysis__Offloading_Network_Foundation_Model_to_SmartNIC\|Nepco]] | 2025 | 流量基础模型 | 部署瓶颈 | 端侧代价 → 分解输入、算子与执行 | 模型通用性与设备资源 | 局部字节模式足以支撑有限前缀下的通用任务 | 设备负载与字段归因 | 原型实测，口径依硬件 |
| [[03-paper-notes/2026-S&P-SaTor__Exploring_Satellite_Routing_in_Tor_to_Reduce_Latency\|SaTor]] | 2026 | Tor 性能 | 约束冲突 | 电路时延与中继选择随机性 → 底层链路 | 路径变化与 RTT | 同一中继选择下卫星链路可缩短部分电路 RTT | 实测校准和多部署模拟 | 实测与模拟分列 |
| [[03-paper-notes/2026-TDSC-CryptoFormer__Multi-Currency_Traffic_Classification_Via_Two-Stage_Transformer_Architecture\|CryptoFormer]] | 2026 | 加密流量分类 | 观测异质 | 多币种明密文与行为混淆 → 两层表示 | 内容及行为的不同可见性 | 自适应融合在混合流量样本中改善会话判断 | 同数据的组件消融 | 单采集基准，密文需单测 |
| [[03-paper-notes/2026-TIFS-HAD__Hierarchical_Adversarial_Defense_for_Network_Intrusion_Detection\|HAD]] | 2026 | 恶意流量检测 | 判定依据 | 原 IDS 受变化影响 → 跨视角补充分数 | 正常参考的可迁移性 | 分层学习的正常参考可补判，但会随漂移失稳 | 固定 FPR 和时间留出 | 控制与历史漂移对照 |
| [[03-paper-notes/2026-TON-Post-Sketch_Machine_Learning_for_Accurate_Flow-Size_Estimation_Across_Sketch_Structures\|PS-ML]] | 2026 | 网络测量 | 读写约束 | 计数饱和与大流稀缺 → 查询侧专门化 | 共享计数压缩的信息损失 | 多行读数改善同写入流大小估计 | 同内存多结构与留出 trace | 真实骨干与合成增强 |
| [[03-paper-notes/2026-TON-SEDMS__Space-Efficient_Dynamic_Metric_Selection_for_Streaming_Telemetry_in_Edge_Networks\|SEDMS]] | 2026 | 网络遥测 | 流式资源 | 全量遥测负担和统计变化 → 摘要与更新 | 空间与信息保留 | 摘要协方差可用于有效指标选择 | 静态/动态、比例、吞吐 | 四设备子集，含拼接 |
| [[03-paper-notes/2026-ICML-Threat2Traffic__Multi-Agent_Environment_Synthesis_for_Malware_Traffic_Generation_from_Threat_Intelligence\|Threat2Traffic]] | 2026 | 恶意流量数据构建 | 采样缺口与真值可靠性 | 从行为覆盖缺口拆分采集失败 | 数据与评估缺口 | 输入与参照分源，逐步核对采集缺失 | 三阶段指标及八类对照 | 评估条件较明确，外部渠道仍待验证 |
| [[03-paper-notes/2026-S&P-A_Context_Is_Worth_a_Thousand_Lies__Evading_Intrusion_Detectors_via_Intelligent_Context_Distortion\|Contorter]] | 2026 | 溯源图稳健性 | 上下文敏感性 | 检测依赖关系 → 区分图的语义与判定 | 观测依赖 | 在安全真值固定时图判定仍随上下文而动 | 同模型的前后结果与标签范围 | 受控实证，模型和数据条件敏感 |
| [[03-paper-notes/2026-S&P-CenRL__A_Framework_for_Performing_Intelligent_Censorship_Measurements\|CenRL]] | 2026 | 互联网测量 | 样本分配与预算 | 固定测量预算 → 按反馈选择 | 测量覆盖 | 有共同阻断倾向的站点组可加速发现 | 模拟同池及真实同预算对照 | 真实候选池有差异 |
| [[03-paper-notes/2026-S&P-Descriptors_of_Exposure__Undermining_Tor_Anonymity_Through_Exploiting_Descriptor_Flood\|Descriptors of Exposure]] | 2026 | 匿名网络可用性 | 实现与协议相互作用 | 缓存计量偏差 → 进程/服务资源 | 逻辑状态与物理存储 | 资源压力可超出缓存逻辑占用预期 | 组件测量与分配器比较 | 网络层外推需权重和配置 |
| [[03-paper-notes/2026-FMANO-Toward_Unified_Network_Traffic_Monitoring_Using_SIR\|SIR]] | 2026 | 流式监测 | 表达与部署差异 | 多语言语义差异 → 统一状态 | 工程与语义 | 有键寄存器自动机可承载代表查询 | 回放语义及编译结构核算 | 五例，硬件吞吐另验 |
| [[03-paper-notes/2026-TDSC-Trustworthy_Traffic_Analysis_via_Large_Language_Models\|MPA-LLM]] | 2026 | 网络流量矩阵 | 多尺度干扰 | 共享模型受分辨率差异影响 → 阶段解耦 | 架构容量及多任务 | 阶段独立参数和任务条件改善部分任务 | 等数据前作及消融与任务共享 | 跨任务与域存在反例 |

## 2026-12-07　论文动机

| 论文 | 作者如何界定缺口 |
| --- | --- |
| [[03-paper-notes/2026-CCS-Brewing_Under_Pressure__More_Realistic_Tor_Flow_Correlation_Considering_Low_FPRs\|ESPRESSO]] | 受控语料中的密集、重复访问可能掩盖真实 Tor 流量在时间、稀疏程度与候选池上的差异。§4 与 §6 先拆清轨迹来源和配对条件，再用独立 CellFlow 对照转换近似，并把低 FPR 与稀有正对纳入实验定义。 |
| [[03-paper-notes/2026-CCS-Evaluating_Practical_Enumeration_and_Blocking_Attacks_on_the_Snowflake_Circumvention_System\|Snowflake 韧性测量]] | 动态代理池规模很大，同一地址是否仍在网取决于周转时间，因此历史可见记录与即时封锁影响对应不同量。§3–5 把累计覆盖、仍可用代理和会合可用性写成可分开度量的研究问题。 |
| [[03-paper-notes/2026-CCS-Frequency-Domain_Mixing_Data_Augmentation_for_Malicious_Traffic_Detection\|Frequency-Domain Mixing]] | 采集环境与工具组合有限时，训练流的统计结构覆盖面不足，普通抖动或置换也可能改变原有业务形态。论文在 §3–4 将问题写成怎样选择可扰动的频域成分，同时控制标签相关结构的变化。 |
| [[03-paper-notes/2026-CCS-Large-Scale_Measurement_and_Real-World_Mitigation_of_Web_Browser_Fingerprinting_in_the_Wild\|Firefox 指纹防护测量]] | 小型自选样本容易高估唯一性，单项特征的高熵也未必转化为组合指纹的边际贡献。§3 由此转向同一人群的样本规模敏感性、OS 分层和去除测量对照，并以群组集中度补充 singleton 比例。 |
| [[03-paper-notes/2026-CCS-PhantomChannel__A_Parasitic_Covert_Channel_via_a_Parsing-Boundary_Blind_Spot_in_BLE_Link-Layer_Traffic\|PhantomChannel]] | 按规范解码得到的分组是无线观测的一种截取。若检测器仅核对解码字段和普通连接状态，它看到的信息可能少于射频观测。§3、§6 把问题落到这两类观测在不同 BLE 状态下的可比性。 |
| [[03-paper-notes/2026-CCS-RT-MD__Host-Centric_Real-Time_Detection_of_Multi-Domain_DNS_Data_Exfiltration\|RT-MD]] | 以域为中心的检测单位很难表达同一主机跨域累积的行为，长窗口又会增加响应时间。§3–4 让检测单位与处置对象对齐，并用有界状态避免每个被访问域都成为独立长期状态。 |
| [[03-paper-notes/2026-CCS-Recovering_Process_Variables_from_Industrial_Network_Traffic_via_Search-Based_Optimization\|PVParser]] | 协议格式推断可以分出字段，实际告警和工艺诊断更关心字段对应哪个过程变量。§2–4 因此加入独立 historian 记录，并分别对照周期发现与变量恢复，以免把任意周期通信当成过程数据真值。 |
| [[03-paper-notes/2026-CCS-When_Tracking_Learns__Learning-Based_Browser_Fingerprinting_Under_Anti-Fingerprinting_Defenses\|LearnedFP]] | 浏览器输出变化并不自动消除设备特征，多次观测可能保留统计相似性。§3、§5–6 把是否仍可重识别放在匹配图库、可用观测和间隔可比的条件下评估。 |
| [[03-paper-notes/2026-CCS-sPAR__(Somewhat)Practical_Anonymous_Router\|sPAR]] | Shi–Wu 的 NIAR 给出单路由器模型，但旧设置依赖某一置换，重复多轮会暴露同一顺序或需要重新初始化。§2 把重复多轮、无可信基础设施、可实现密码原语三个要求合成同一系统问题。 |
| [[03-paper-notes/2026-TDSC-AURORA-ETC__Lifelong_Encrypted_Traffic_Classification_Through_Self-Supervised_Pretraining_and_AutoML-Guided_Adaptation\|AURORA-ETC]] | 固定模型无法持续跟随应用和协议变化，周期性全量更新又会耗费算力和标签并遗忘历史类别。§III–IV 将是否更新、更新多大以及更新后如何交付拆成独立决策。 |
| [[03-paper-notes/2026-TIFS-IPv6_Address_Correlation_Attacks_on_Encrypted_Traffic_via_Self-Supervised_Contrastive_Learning\|6Falcon]] | 地址标识变化能减少地址本身的追踪，流量行为变化的速度与地址轮换可能不同。§III–VI 将跨期可识别性与标注成本合成问题，并用少样本与持久标注可得性区分任务设定。 |
| [[03-paper-notes/2026-TIFS-OceanWhisper__A_Covert_Communication_Scheme_for_Time-Varying_Underwater_Acoustic_Channels\|OceanWhisper]] | 时变水下传播同时带来多径和多普勒扩展，固定编码与网格化估计在复杂场景会产生失配。§II–IV 将问题拆成接收端估计误差、码块可靠性、监听侧判断与消息认证。 |
| [[03-paper-notes/2026-TON-FlowETC__Behavioral_Modeling_and_Adaptive_Decision_for_Encrypted_Traffic_Classification\|FlowETC]] | 一条流的大小均值可能相近，方向分布、包大小峰和复用行为仍可区分应用。开放部署中的未知应用比例会变化。论文据此把表征的信息量与接受/拒绝决策拆成两个可独立检验的问题。§I、§IV。 |
| [[03-paper-notes/2026-TON-Learning_Invariant_Website_Fingerprints_Across_Heterogeneous_Encrypted_Proxy_Environments\|X-EPRINT]] | 同一网站在不同浏览器和加密代理组合中会产生不同的连接行为，故原有同环境成绩不足以衡量隐私风险。§II 用目标环境可识别性定义两个任务，避免把少量目标标注和严格域外留出混写为一项泛化能力。 |

## 关联研究问题与对照

[[16-research-problems/environment-crossing|隐藏地址后，包长分类是否仍依赖平台？]] · [[16-research-problems/threshold-transfer|源域低误报阈值能否跨背景维持？]] · [[00-dashboard/research-workbench|研究工作台]]

## 2026-12-29　动机对读

[[deep-semantic-review|逐篇复核]]。以下为对论证功能的分析推断，链接保留旧笔记的实际章节位置。

| 论文 | 起点 | 评价难点 | 问题转化 | 证据页 |
| --- | --- | --- | --- | --- |
| [[03-paper-notes/2024-S&P-Real-Time_Website_Fingerprinting_Defense_via_Traffic_Cluster_Anonymization#3.4 问题发现路径（原文复核）\|Palette]] | 需求驱动 | 跨预算比较可能把多付出的代价计作防护收益 | 把轨迹相似的访问归入共享模板的簇 | [[00-inbox/PDFs/2024-S&P-Real-Time_Website_Fingerprinting_Defense_via_Traffic_Cluster_Anonymization.pdf#page=10\|PDF 10]] |
| [[03-paper-notes/2025-CCS-Swallow__A_Transfer-Robust_Website_Fingerprinting_Attack_via_Consistent_Feature_Learning#3.4 问题发现路径（原文复核）\|Swallow]] | 现象驱动 | 换域时丢失的可能是交互模式，也可能是目标标签 | 用一致交互特征配合增强，按标注量比较迁移 | [[00-inbox/PDFs/2025-CCS-Swallow__A_Transfer-Robust_Website_Fingerprinting_Attack_via_Consistent_Feature_Learning.pdf#page=18\|PDF 18]] |
| [[03-paper-notes/2025-CCS-Training_with_Only_1.0 ‰_Samples__Malicious_Traffic_Detection_via_Cross-Modality_Feature_Fusion#3.4 问题发现路径（原文复核）\|tFusion]] | 需求驱动 | 训练比例相同不代表标注工时相同 | 用包、流和主机的互补关系降低监督需求 | [[00-inbox/PDFs/2025-CCS-Training_with_Only_1.0 ‰_Samples__Malicious_Traffic_Detection_via_Cross-Modality_Feature_Fusion.pdf#page=9\|PDF 9]] |
| [[03-paper-notes/2025-NIPS-Gated_Attention_for_Larg#3.4 问题发现路径（原文复核）\|Gated Attention]] | 技术驱动 | 参数增量、非线性与门控位置都可能解释收益 | 对照不同门控位置和粒度，再观察稀疏性 | [[00-inbox/PDFs/2025-NIPS-Gated_Attention_for_Larg.pdf#page=5\|PDF 5]] |
| [[03-paper-notes/2025-S&P-SoK_Decoding_the_Enigma_of_Encrypted_Network_Traffic_Classifiers#3.4 问题发现路径（原文复核）\|SoK Enigma]] | 评估驱动 | 单看分类分数无法判断输入中哪类字段起作用 | 先查协议组成，再比较保留长度的输入变换 | [[00-inbox/PDFs/2025-S&P-SoK_Decoding_the_Enigma_of_Encrypted_Network_Traffic_Classifiers.pdf#page=13\|PDF 13]] |
| [[03-paper-notes/2025-S&P-TrafficFormer_An_Efficient_Pre-trained_Model_for_Traffic_Data#3.3 问题发现路径\|TrafficFormer]] | 技术驱动 | 固定 token 上限会同时改变覆盖字节数 | 把编码单元和输入长度分为两轴 | [[00-inbox/PDFs/2025-S&P-TrafficFormer_An_Efficient_Pre-trained_Model_for_Traffic_Data.pdf#page=13\|PDF 13]] |
| [[03-paper-notes/2025-USENIX-CertTA__Certified_Robustness_Made_Practical_for_Learning-Based_Traffic_Analysis#§3.3 问题发现路径\|CertTA]] | 评估驱动 | 认证曲线随预算和允许的变化范围改变 | 在相同威胁定义下分数据集比较认证曲线 | [[00-inbox/PDFs/2025-USENIX-CertTA__Certified_Robustness_Made_Practical_for_Learning-Based_Traffic_Analysis.pdf#page=10\|PDF 10]] |
| [[03-paper-notes/2024-arXiv-TrafficGPT__Breaking_the_Token_Barrier_for_Efficient_Long_Traffic_Analysis_and_Generation#3.4 问题发现路径\|TrafficGPT]] | 技术驱动 | 增加上下文同时改变可见信息与计算成本 | 以长上下文编码分别服务分类和生成 | [[00-inbox/PDFs/2024-arXiv-TrafficGPT__Breaking_the_Token_Barrier_for_Efficient_Long_Traffic_Analysis_and_Generation.pdf#page=5\|PDF 5]] |
| [[03-paper-notes/2020-CCS-TrafficSliver__Fighting_Website_Fingerprinting_Attacks_with_Traffic_Splitting#3.2 问题发现路径 (Problem Discovery)\|TrafficSliver]] | 现象驱动 | 单一的分流标签隐藏了观测单位差异 | 比较应用层与网络层两类条件 | [[00-inbox/PDFs/2020-CCS-TrafficSliver__Fighting_Website_Fingerprinting_Attacks_with_Traffic_Splitting.pdf#page=10\|PDF 10]] |
| [[03-paper-notes/2020-NDSS-Detecting_Probe-resistant_Proxies#3.4 问题发现路径（原文复核）\|代理测量中的无响应]] | 评估驱动 | 仅凭一种观测给服务归类可能引入选择偏差 | 对照不同样本来源并保留无法归属的记录 | [[00-inbox/PDFs/2020-NDSS-Detecting_Probe-resistant_Proxies.pdf#page=7\|PDF 7]] |
| [[03-paper-notes/2020-USENIX-Zero-delay_Lightweight_Defenses_against_Website_Fingerprinting#3.4 问题发现路径\|FRONT 与 GLUE]] | 需求驱动 | 降低等待时间与减少流量开销是不同目标 | 分别评估前段保护和访问边界干预 | [[00-inbox/PDFs/2020-USENIX-Zero-delay_Lightweight_Defenses_against_Website_Fingerprinting.pdf#page=8\|PDF 8]] |
| [[03-paper-notes/2021-USENIX-LZR__Identifying_Unexpected_Internet_Services#3.4 问题发现路径（原文复核）\|LZR]] | 评估驱动 | 两种分母可产生相同的 96% 数字 | 按端口分组并以未完成应用握手为条件复读比例 | [[00-inbox/PDFs/2021-USENIX-LZR__Identifying_Unexpected_Internet_Services.pdf#page=4\|PDF 4]] |
| [[03-paper-notes/2023-CCS-Realistic_Website_Fingerprinting_by_Augmenting_Network_Traces#3.4 问题发现路径（原文复核）\|NetCLR]] | 现象驱动 | 随机留出访问未覆盖条件迁移 | 把训练和测试环境交叉，固定每类标注数 | [[00-inbox/PDFs/2023-CCS-Realistic_Website_Fingerprinting_by_Augmenting_Network_Traces.pdf#page=11\|PDF 11]] |
| [[03-paper-notes/2023-S&P-SoK__A_Critical_Evaluation_of_Efficient_Website_Fingerprinting_Defenses#3.4 问题发现路径（原文复核）\|网站指纹防御 SoK]] | 评估驱动 | 识别率、信息泄漏与工程成本无法互换 | 在同一评估框架中分层报告三种量 | [[00-inbox/PDFs/2023-S&P-SoK__A_Critical_Evaluation_of_Efficient_Website_Fingerprinting_Defenses.pdf#page=11\|PDF 11]] |
| [[03-paper-notes/2024-USENIX-Stop__Don't_Click_Here_Anymore__Boosting_Website_Fingerprinting_By_Considering_Sets_of_Subpages#3.4 问题发现路径（原文复核）\|子页面集合与站点标签]] | 现象驱动 | 同时观测更多页面也会给一次判断增加信息 | 把监督和决策单位扩展到页面集合 | [[00-inbox/PDFs/2024-USENIX-Stop__Don’t_Click_Here_Anymore__Boosting_Website_Fingerprinting_By_Considering_Sets_of_Subpages.pdf#page=12\|PDF 12]] |
| [[03-paper-notes/2025-INFOCOM-Cross-Environmental_Website_Fingerprinting#3.4 问题发现路径\|X-EPRINT 会议版]] | 现象驱动 | 目标标签可用量也会改变任务 | 分开比较跨浏览器、跨代理和少样本适配 | [[00-inbox/PDFs/2025-INFOCOM-Cross-Environmental_Website_Fingerprinting.pdf#page=7\|PDF 7]] |
| [[03-paper-notes/2025-USENIX-Censorship_Evasion_with_Unidentified_Protocol_Generation#3.4 问题发现路径（原文复核）\|UPGen]] | 评估驱动 | 相同名称的误报率未必使用同一种背景 | 分开评估误伤风险和运行开销 | [[00-inbox/PDFs/2025-USENIX-Censorship_Evasion_with_Unidentified_Protocol_Generation.pdf#page=10\|PDF 10]] |
| [[03-paper-notes/2026-NDSS-CELLSHIFT__RTT-Aware_Trace_Transduction_for_Real-World_Website_Fingerprinting#3.4 问题发现路径（原文复核）\|CellShift]] | 评估驱动 | 没有同电路双侧记录就缺少直接转换参照 | 用双侧配对检验转换，再单独考察下游任务 | [[00-inbox/PDFs/2026-NDSS-CELLSHIFT__RTT-Aware_Trace_Transduction_for_Real-World_Website_Fingerprinting.pdf#page=10\|PDF 10]] |
| [[03-paper-notes/2026-NDSS-Enhancing_Website_Fingerprinting_Attacks_against_Traffic_Drift#3.4 问题发现路径（原文复核）\|Proteus]] | 现象驱动 | 仅按间隔天数无法分离变化来源 | 把漂移来源分组，比较基础模型和适配方案 | [[00-inbox/PDFs/2026-NDSS-Enhancing_Website_Fingerprinting_Attacks_against_Traffic_Drift.pdf#page=10\|PDF 10]] |
| [[03-paper-notes/2026-NDSS-Lightening_the_Load__A_Cluster-Based_Framework_or_A_Lower-Overhead__Provable_Website_Fingerprinting_Defense#3.4 问题发现路径（原文复核）\|聚类防护的准确率上界]] | 评估驱动 | 单一配置接近上界不能说明处处紧致 | 把匿名集合规模与理论界限放在同一对照中 | [[00-inbox/PDFs/2026-NDSS-Lightening_the_Load__A_Cluster-Based_Framework_or_A_Lower-Overhead__Provable_Website_Fingerprinting_Defense.pdf#page=13\|PDF 13]] |
| [[03-paper-notes/2026-NSDI-SketchPipe__Toward_Accurate_Sketch-based_Network_Measurement_on_Multi-Pipeline_Switches_with_Splitless_Sketch_Placement#3.4 问题发现路径\|SketchPipe]] | 需求驱动 | 局部计数汇总的误差随流量分配改变 | 在约束总资源时改变倾斜度与流水线数量 | [[00-inbox/PDFs/2026-NSDI-SketchPipe__Toward_Accurate_Sketch-based_Network_Measurement_on_Multi-Pipeline_Switches_with_Splitless_Sketch_Placement.pdf#page=11\|PDF 11]] |
| [[03-paper-notes/2026-USENIX-Breaking_the_Boundaries__Analyzing_QUIC_Frame-Packet_Interactions_With_QUIC-Attacker#3.4 问题发现路径（原文复核）\|QUIC 实现一致性评价]] | 评估驱动 | 差异可能来自规范允许的实现选择 | 分别记录规范要求、测试覆盖和观测结果 | [[00-inbox/PDFs/2026-USENIX-Breaking_the_Boundaries__Analyzing_QUIC_Frame-Packet_Interactions_With_QUIC-Attacker.pdf#page=11\|PDF 11]] |
| [[03-paper-notes/2026-USENIX-Crypto_Wars_in_Secure_Messaging__Covert_Channels_in_Signal_Despite_Leaked_Keys#3.4 问题发现路径（原文复核）\|安全消息应用的成本]] | 评估驱动 | 单个汇总值掩盖执行环境 | 按平台分开阅读时延 | [[00-inbox/PDFs/2026-USENIX-Crypto_Wars_in_Secure_Messaging__Covert_Channels_in_Signal_Despite_Leaked_Keys.pdf#page=15\|PDF 15]] |
| [[03-paper-notes/2026-USENIX-From_Symmetry_toward_Weak_Asymmetry__Secure_Steganography_under_the_Receiver's_Partial_Channel_Knowledge#3.4 问题发现路径（原文复核）\|部分信道知识的研究边界]] | 文献驱动 | 先验条件变化可能与实现差异同时出现 | 按假设、经验设置、结果范围三栏阅读 | [[00-inbox/PDFs/2026-USENIX-From_Symmetry_toward_Weak_Asymmetry__Secure_Steganography_under_the_Receiver's_Partial_Channel_Knowledge.pdf#page=14\|PDF 14]] |
| [[03-paper-notes/2026-USENIX-Hop__A_Modern_Transport_and_Remote_Access_Protocol#3.4 问题发现路径（原文复核）\|Hop]] | 需求驱动 | 首屏更快不能说明持续吞吐更高 | 在同一网络条件下分开比较建连与传输 | [[00-inbox/PDFs/2026-USENIX-Hop__A_Modern_Transport_and_Remote_Access_Protocol.pdf#page=13\|PDF 13]] |
| [[03-paper-notes/2026-arXiv-AVP-Inspect__Coordinated_Cyber-Physical_Testing_for_Privacy_Analysis_of_COTS_Apple_Vision_Pro_Applications#3.4 问题发现路径\|AVP-Inspect]] | 需求驱动 | 未触发的行为可能不会出现在网络记录中 | 先量化探索覆盖再讨论隐私观察 | [[00-inbox/PDFs/2026-arXiv-AVP-Inspect__Coordinated_Cyber-Physical_Testing_for_Privacy_Analysis_of_COTS_Apple_Vision_Pro_Applications.pdf#page=10\|PDF 10]] |
| [[03-paper-notes/2025-WWW-AdvTG__An_Adversarial_Traffic_Generation_Framework_to_Deceive_DL-Based_Malicious_Traffic_Detection_Models#3.4 问题发现路径（原文复核）\|AdvTG]] | 评估驱动 | 单看原始 F1 会漏掉受扰子集的错误 | 区分基础集和扩展集上的模型稳定性 | [[00-inbox/PDFs/2025-WWW-AdvTG__An_Adversarial_Traffic_Generation_Framework_to_Deceive_DL-Based_Malicious_Traffic_Detection_Models.pdf#page=7\|PDF 7]] |
| [[03-paper-notes/2025-WWW-Do_Not_Trust_What_They_Tell__Exposing_Malicious_Accomplices_in_Tor_via_Anomalous_Circuit_Detection#3.4 问题发现路径（原文复核）\|Tor 电路异常测量]] | 现象驱动 | 节点角色和共同在线时间也会改变共现率 | 在相同电路用途和可见期内比较观测 | [[00-inbox/PDFs/2025-WWW-Do_Not_Trust_What_They_Tell__Exposing_Malicious_Accomplices_in_Tor_via_Anomalous_Circuit_Detection.pdf#page=8\|PDF 8]] |
| [[03-paper-notes/2025-WWW-Facing_Anomalies_Head-On__Network_Traffic_Anomaly_Detection_via_Uncertainty_Inspired_Inter-Sample_Differences#3.4 问题发现路径（原文复核）\|UnDiff]] | 现象驱动 | 训练域和测试域互换可能改变异常分数分布 | 将迁移方向作为比较条件 | [[00-inbox/PDFs/2025-WWW-Facing_Anomalies_Head-On__Network_Traffic_Anomaly_Detection_via_Uncertainty_Inspired_Inter-Sample_Differences.pdf#page=7\|PDF 7]] |
| [[03-paper-notes/2025-WWW-Helios__Learning_and_Adaptation_of_Matching_Rules_for_Continual_In_Network_Malicious_Traffic_Detection#3.4 问题发现路径（原文复核）\|Helios]] | 需求驱动 | 准确的新规则未必能及时完成下发 | 同时考察规则规模、更新时间和硬件限制 | [[00-inbox/PDFs/2025-WWW-Helios__Learning_and_Adaptation_of_Matching_Rules_for_Continual_In_Network_Malicious_Traffic_Detection.pdf#page=8\|PDF 8]] |
| [[03-paper-notes/2025-WWW-ODNS_Clustering__Unveiling_Client-Side_Dependency_in_Open_DNS_Infrastructure#3.4 问题发现路径（原文复核）\|ODNS Clustering]] | 评估驱动 | 按地址数统计会高估独立观测覆盖 | 按解析依赖关系重新定义分组 | [[00-inbox/PDFs/2025-WWW-ODNS_Clustering__Unveiling_Client-Side_Dependency_in_Open_DNS_Infrastructure.pdf#page=4\|PDF 4]] |
| [[03-paper-notes/2026-NSDI-FENIX__Enabling_In-Network_DNN_Inference_with_FPGA-Enhanced_Programmable_Switches#3.4 问题发现路径（原文复核）\|FENIX]] | 需求驱动 | 包级和流级判断需要不同等待时间 | 将输入粒度和模型选择分别列为条件 | [[00-inbox/PDFs/2026-NSDI-FENIX__Enabling_In-Network_DNN_Inference_with_FPGA-Enhanced_Programmable_Switches.pdf#page=11\|PDF 11]] |
| [[03-paper-notes/2026-WWW-Cardinality_is_Not_Enough__Super_Host_Detection_via_Segmented_Cardinality_Estimation#3.4 问题发现路径（原文复核）\|分段基数估计]] | 现象驱动 | 简单基数遗漏了地址空间分布 | 按分段覆盖重新刻画传播范围 | [[00-inbox/PDFs/2026-WWW-Cardinality_is_Not_Enough__Super_Host_Detection_via_Segmented_Cardinality_Estimation.pdf#page=6\|PDF 6]] |
| [[03-paper-notes/2026-WWW-Eclipse_Attacks_on_Ethereum’s_Peer-to-Peer_Network#3.4 问题发现路径（原文复核）\|以太坊 P2P 可用性]] | 评估驱动 | 受控环境下的可行性容易被当作现实发生概率 | 把实验条件和自然网络覆盖分开核查 | [[00-inbox/PDFs/2026-WWW-Eclipse_Attacks_on_Ethereum’s_Peer-to-Peer_Network.pdf#page=7\|PDF 7]] |
| [[03-paper-notes/2026-WWW-Forge__A_Robust_Multi-tab_Website_Fingerprinting_Attack_Via_Blind_Source_Separation#3.4 问题发现路径（原文复核）\|Forge]] | 现象驱动 | 闭集标签集合与开放候选排序的目标不同 | 按标签页数和候选集分别比较 | [[00-inbox/PDFs/2026-WWW-Forge__A_Robust_Multi-tab_Website_Fingerprinting_Attack_Via_Blind_Source_Separation.pdf#page=6\|PDF 6]] |
| [[03-paper-notes/2026-WWW-HiFi-WF__Toward_Realistic_Website_Fingerprinting_with_Multi-tab_and_Subpage_Recognition#3.4 问题发现路径（原文复核）\|HiFi-WF]] | 现象驱动 | 同时改变两者无法定位性能来源 | 固定标签页数量后比较主页与子页 | [[00-inbox/PDFs/2026-WWW-HiFi-WF__Toward_Realistic_Website_Fingerprinting_with_Multi-tab_and_Subpage_Recognition.pdf#page=7\|PDF 7]] |
| [[03-paper-notes/2026-WWW-JitterSketch__Finding_Jittery_Flows_in_Network_Streams#3.4 问题发现路径（原文复核）\|JitterSketch]] | 需求驱动 | 间隔突增与突减的检测成本不同 | 将相邻包间隔变化定义为事件 | [[00-inbox/PDFs/2026-WWW-JitterSketch__Finding_Jittery_Flows_in_Network_Streams.pdf#page=6\|PDF 6]] |
| [[03-paper-notes/2026-WWW-Less_is_More__Simplifying_Network_Traffic_Classification_Leveraging_RFCs#3.4 问题发现路径（原文复核）\|LiM]] | 技术驱动 | 提取成本和分类器成本可能同时变化 | 对照 RFC 表示配简单分类器的精度与扩展性 | [[00-inbox/PDFs/2026-WWW-Less_is_More__Simplifying_Network_Traffic_Classification_Leveraging_RFCs.pdf#page=5\|PDF 5]] |
| [[03-paper-notes/2026-WWW-RoFiRe__Robust_Website_Fingerprinting_on_Real-World_Tor_Traffic_via_Improved_Augmentation_and_Normalization#3.4 问题发现路径（原文复核）\|RoFiRe]] | 现象驱动 | 增强也会增加训练实例数量 | 分开考察窗口变换与归一化 | [[00-inbox/PDFs/2026-WWW-RoFiRe__Robust_Website_Fingerprinting_on_Real-World_Tor_Traffic_via_Improved_Augmentation_and_Normalization.pdf#page=7\|PDF 7]] |
| [[03-paper-notes/2026-WWW-Robust_LLM-Based_Website_Fingerprinting_under_Dynamic_Real-World_Conditions#3.4 问题发现路径（原文复核）\|TraVerse]] | 现象驱动 | 表征与额外无标签语料可能共同提高表现 | 将预训练访问范围与下游更新范围分开 | [[00-inbox/PDFs/2026-WWW-Robust_LLM-Based_Website_Fingerprinting_under_Dynamic_Real-World_Conditions.pdf#page=8\|PDF 8]] |
| [[03-paper-notes/2026-WWW-SemFuzz__A_Semantics-Aware_Fuzzing_Framework_for_Network_Protocol_Implementations#3.4 问题发现路径（原文复核）\|SemFuzz]] | 评估驱动 | 实现差异有时来自规范允许的选择 | 按参考规范和人工确认分层审查 | [[00-inbox/PDFs/2026-WWW-SemFuzz__A_Semantics-Aware_Fuzzing_Framework_for_Network_Protocol_Implementations.pdf#page=6\|PDF 6]] |
| [[03-paper-notes/2026-WWW-Tracking_the_Stray_Sheep__Understanding_DNS_Response_Manipulation_in_the_Wild#3.4 问题发现路径（原文复核）\|DNS 响应测量]] | 评估驱动 | 合法调度也会改变响应 | 先界定可比路径，再区分异常与未决 | [[00-inbox/PDFs/2026-WWW-Tracking_the_Stray_Sheep__Understanding_DNS_Response_Manipulation_in_the_Wild.pdf#page=5\|PDF 5]] |
| [[03-paper-notes/2026-WWW-Unveiling_the_Underground_Phishing_Ecosystem__A_12-Year_Longitudinal_Study_of_Deep_and_Dark_Web_Forums#3.4 问题发现路径（原文复核）\|地下论坛纵向测量]] | 评估驱动 | 论坛覆盖与术语变化可能改变长期曲线 | 把抽取误差与年份构成分开检查 | [[00-inbox/PDFs/2026-WWW-Unveiling_the_Underground_Phishing_Ecosystem__A_12-Year_Longitudinal_Study_of_Deep_and_Dark_Web_Forums.pdf#page=4\|PDF 4]] |
| [[03-paper-notes/2026-WWW-Zero-Shot_Forecasting_of_Network_Dynamics_through_Weight_Flow_Matching#3.4 问题发现路径（原文复核）\|权重流匹配]] | 技术驱动 | 域内拟合好未必能在域外保持优势 | 把生成方法与参数留出分栏 | [[00-inbox/PDFs/2026-WWW-Zero-Shot_Forecasting_of_Network_Dynamics_through_Weight_Flow_Matching.pdf#page=8\|PDF 8]] |
| [[03-paper-notes/2026-NSDI-HybridMesh__A_Hardware-software_Hybrid_Approach_for_Accelerating_Service_Mesh_Ingress#3.4 问题发现路径（原文复核）\|HybridMesh]] | 需求驱动 | 分析算子的开销与整个入口链路的开销并不相同 | 先定位瓶颈，再对照软硬件协同后的完整路径 | [[00-inbox/PDFs/2026-NSDI-HybridMesh__A_Hardware-software_Hybrid_Approach_for_Accelerating_Service_Mesh_Ingress.pdf#page=4\|PDF 4]] |
| [[03-paper-notes/2026-NSDI-Iceberg__Automated_Verification_of_DNS_Authoritative_Engines_via_Just-in-Time_Summarization#3.4 问题发现路径（原文复核）\|Iceberg]] | 需求驱动 | 只计确认结果会忽略移植成本 | 把覆盖与人工投入分别量化 | [[00-inbox/PDFs/2026-NSDI-Iceberg__Automated_Verification_of_DNS_Authoritative_Engines_via_Just-in-Time_Summarization.pdf#page=12\|PDF 12]] |
| [[03-paper-notes/2026-NSDI-OpenOptics__Enabling_Open_Research_and_Implementation_of_Optical_Data_Center_Networks#3.2 问题发现路径\|OpenOptics]] | 需求驱动 | 仅靠单一仿真参数难以说明真实工作负载的影响 | 用可复核的硬件条件对照测量与调度行为 | [[00-inbox/PDFs/2026-NSDI-OpenOptics__Enabling_Open_Research_and_Implementation_of_Optical_Data_Center_Networks.pdf#page=12\|PDF 12]] |
| [[03-paper-notes/2026-NSDI-SPLIDT__Partitioned_Decision_Trees_for_Scalable_Stateful_Inference_at_Line_Rate#3.4 问题发现路径（原文复核）\|SPLIDT]] | 需求驱动 | 单独提高准确率可能压缩并发容量 | 按相同流容量比较 F1 前沿 | [[00-inbox/PDFs/2026-NSDI-SPLIDT__Partitioned_Decision_Trees_for_Scalable_Stateful_Inference_at_Line_Rate.pdf#page=10\|PDF 10]] |
| [[03-paper-notes/2026-NSDI-Supercharging_Packet-level_Network_Simulation_of_Large_Model_Training_via_Memoization_and_Fast-Forwarding#3.2 问题发现路径\|Wormhole]] | 需求驱动 | 加速过程可能错过瞬态事件 | 分开核算复用和快进的收益，并检查误差 | [[00-inbox/PDFs/2026-NSDI-Supercharging_Packet-level_Network_Simulation_of_Large_Model_Training_via_Memoization_and_Fast-Forwarding.pdf#page=11\|PDF 11]] |
| [[03-paper-notes/2026-USENIX-DNS_Cache_Poisoning_Like_it’s_2006#3.4 问题发现路径（原文复核）\|DNS 缓存风险评估]] | 评估驱动 | 一个受控点不代表一般部署的风险 | 按负载与实现条件分组解释结果 | [[00-inbox/PDFs/2026-USENIX-DNS_Cache_Poisoning_Like_it’s_2006.pdf#page=13\|PDF 13]] |
| [[03-paper-notes/2026-USENIX-DaLens__Charting_DNS_Self-Amplification_Threats_at_Large#3.4 问题发现路径（原文复核）\|DaLens]] | 评估驱动 | 按入口数量估算独立主体会重复计数 | 区分入口、出口集合与递归核心的观测单位 | [[00-inbox/PDFs/2026-USENIX-DaLens__Charting_DNS_Self-Amplification_Threats_at_Large.pdf#page=11\|PDF 11]] |
| [[03-paper-notes/2026-USENIX-Generating_Precise_Format_Specification_for_Network_Protocols_Through_Adversarial_LLM_Interactions#3.4 问题发现路径（原文复核）\|SPAR]] | 评估驱动 | 只比较生成条目数会忽略错误字段和缺漏 | 在同一参考规格下分开计算精确率与召回 | [[00-inbox/PDFs/2026-USENIX-Generating_Precise_Format_Specification_for_Network_Protocols_Through_Adversarial_LLM_Interactions.pdf#page=11\|PDF 11]] |
