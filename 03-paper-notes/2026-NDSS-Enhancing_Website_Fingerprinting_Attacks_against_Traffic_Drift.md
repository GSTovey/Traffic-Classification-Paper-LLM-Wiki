---
type: paper
doi: "10.14722/ndss.2026.230059"
url: "https://www.ndss-symposium.org/ndss-paper/enhancing-website-fingerprinting-attacks-against-traffic-drift/"
citation_key: "deng2026enhancing"
pdf: "00-inbox/PDFs/2026-NDSS-Enhancing_Website_Fingerprinting_Attacks_against_Traffic_Drift.pdf"
title_original: "Enhancing Website Fingerprinting Attacks against Traffic Drift"
authors: ["Xinhao Deng", "Yixiang Zhang", "Qi Li", "Zhuotao Liu", "Yabo Wang", "Ke Xu"]
mineru_md: "02-parsed-markdown/2026-NDSS-Enhancing_Website_Fingerprinting_Attacks_against_Traffic_Drift.md"
task: [website-fingerprinting, traffic-drift-adaptation]
method: [unsupervised-domain-adaptation, MMD, entropy-minimization, GMM-pseudo-labeling]
dataset: [real-world-tor-traces]
code: "论文中声明已开源，URL未在本地笔记中明确"
reading_level: L3
relevance: high
year: 2026
venue: "NDSS 2026"
status: deep-analyzed
tags:
  - website-fingerprinting
  - encrypted-traffic-analysis
  - traffic-drift
  - unsupervised-domain-adaptation
  - tor
  - pseudo-labeling
related_concepts:
  - "[[04-concepts/website-fingerprinting]]"
  - "[[encrypted-traffic-analysis]]"
  - "[[survey-website-fingerprinting]]"
  - "[[traffic-representation-learning]]"
  - "[[few-shot-traffic-learning]]"
updated: "2026-11-20"
deep_analysis_verified: "2026-11-03"
deep_analysis_sources: ["03-paper-notes/2026-NDSS-Enhancing_Website_Fingerprinting_Attacks_against_Traffic_Drift.md", "02-parsed-markdown/2026-NDSS-Enhancing_Website_Fingerprinting_Attacks_against_Traffic_Drift.md"]
evidence_audit: "source-linked; existing numerical claims remain subject to source-location review"
research_area: ["加密流量分析与时序漂移"]
title_cn: "增强网站指纹方法对流量漂移的鲁棒性"
paper_id: TP-00134
---

# Enhancing Website Fingerprinting Attacks against Traffic Drift

## 0. 元信息

| 字段 | 内容 |
|---|---|
| **标题** | Enhancing Website Fingerprinting Attacks against Traffic Drift |
| **作者** | Xinhao Deng, Yixiang Zhang, Qi Li, Zhuotao Liu, Yabo Wang, Ke Xu |
| **机构** | 清华大学 INSC / DCST, 蚂蚁集团, 中关村实验室 |
| **会议** | NDSS 2026 |
| **数据集** | 350,000+ 真实 Tor 流量 trace（2024年3月–12月，2025年6月–7月），102个监控网站 + 20,000个非监控网站 |
| **代码** | 已开源（论文中有链接） |
| **关键词** | Website Fingerprinting, Traffic Drift, Unsupervised Domain Adaptation, MMD, Pseudo-Labeling, Tor |

## 1. 研究动机与问题定义

### 1.1 核心问题

深度学习驱动的网站指纹（WF）攻击在受控条件下效果显著，但在真实部署中面临**流量漂移（traffic drift）**问题——网站内容更新、Tor版本变化、用户浏览行为改变、网络条件波动等因素导致训练阶段与部署阶段的流量分布不一致，模型性能大幅下降。

### 1.2 现有方法的局限

| 方法类别 | 代表工作 | 局限性 |
|---|---|---|
| 周期性重训练 | DF, ARES, Tik-Tok | 需大规模标注数据，无法及时适应漂移 |
| 少样本微调 | TF, NetCLR, GANDALF | 仍依赖反映部署条件的标注流量 |
| 在线自适应 | OnlineWF | 从Tor出口节点收集标注流量，入口与出口流量模式差异大 |
| 数据增强+对比学习 | NetCLR | 仅对特定类型漂移有效，无法处理未知客户端侧因素 |

### 1.3 问题本质

现有WF攻击均**无法处理多源、动态演化的流量漂移**。在攻击阶段，攻击者只能获取无标签的漂移流量，而无法获取标注数据。因此需要一种**无需标签、仅利用无标注漂移流量进行在线自适应**的框架。

## 2. 方法：Proteus框架

### 2.1 核心思想

Proteus是一个**自适应WF攻击框架**，在攻击阶段持续利用无标签漂移流量微调现有DL-based WF模型，使其近实时适应流量漂移。核心洞见：**同一网站的原始流量与漂移流量之间存在内在关系**，可通过特征分布对齐来捕获这种关系。

### 2.2 三大模块

#### 模块一：特征分布对齐（Feature Distribution Alignment）

| 要素 | 说明 |
|---|---|
| **目标** | 最小化原始流量与漂移流量特征分布的差异 |
| **方法** | 高斯核函数映射至RKHS → 最小化MMD |
| **关键技术** | 动态带宽高斯核（自适应调整核带宽σ） |
| **损失函数** | L1 = (1/N²)ΣΣk(z_o^i, z_o^j) + (1/M²)ΣΣk(z_d^i, z_d^j) - (2/NM)ΣΣk(z_o^i, z_d^j) |
| **带宽公式** | σ = √((1/NM)ΣΣ\|\|z_o^i - z_d^j\|\|²) |
| **防止退化** | 同时最大化原始/漂移流量内部特征距离，保持类内变异 |

#### 模块二：模型置信度增强（Model Confidence Enhancement）

| 要素 | 说明 |
|---|---|
| **目标** | 提升模型对漂移流量的预测置信度 |
| **方法** | 优化预测的熵分布（Shannon entropy） |
| **关键技术** | batch内多样性约束机制 |
| **损失函数** | L2 = (1/B)ΣH(p_i) - H((1/B)Σp_j) |
| **设计要点** | 最小化每个样本的预测熵（提高置信度）+ 最大化batch内平均预测的熵（保证多样性，防止退化为单一类别） |

#### 模块三：自适应伪标签（Adaptive Pseudo-Labeling）

| 要素 | 说明 |
|---|---|
| **目标** | 生成可靠的伪标签用于有监督微调 |
| **方法** | 高斯混合模型（GMM）估计正确预测概率 |
| **GMM结构** | 两个高斯分量分别建模正确/错误预测的熵分布 |
| **参数更新** | EM算法 |
| **伪标签筛选** | 后验概率超过阈值的预测作为可靠伪标签 |
| **归一化** | 熵值归一化至[0,1]区间 |

### 2.3 整体流程

```
原始流量 + 漂移流量 → 特征分布对齐（MMD最小化）
    → 模型置信度增强（熵优化）
        → 自适应伪标签（GMM筛选）
            → 有监督微调 → 增强后的WF模型
```

### 2.4 与现有攻击的兼容性

Proteus可**无缝集成**现有DL-based WF攻击（如RF、ARES、DF等），仅需替换微调模型，不修改特征提取和模型架构。

## 3. 威胁模型

| 要素 | 说明 |
|---|---|
| **攻击者位置** | 客户端与Tor入口节点之间（ISP、AS、本地网络管理员） |
| **攻击能力** | 记录加密流量，不可解密 |
| **场景** | 闭合世界 + 开放世界 |
| **漂移类型** | 客户端侧（浏览行为/Tor版本）、服务器侧（网站内容更新）、网络侧（网络条件变化） |
| **防御考虑** | 客户端可部署WF防御（WTF-PAD, obfs4, Front） |

## 4. 实验设计

### 4.1 数据集概览

| 数据集 | 规模 | 漂移类型 | 时间跨度 |
|---|---|---|---|
| 时间漂移 | 140,000+ traces | 网站内容随时间变化 | 9个月（Day 14/30/90/150/270） |
| Tor版本漂移 | 100,000+ traces | Tor 0.4.5/0.4.6/0.4.7/0.4.8 | 2024年7月 |
| 网络条件漂移 | 34,000+ traces | SG/JP/USA/DE/UK五国 | 2024年12月 |
| 浏览行为漂移 | 20,000+ traces | 首页 vs 子页面 | 2024年11月 |
| 开放世界 | 160,000+ traces | 内容变化 + 非监控网站 | 2024年3月–12月 |
| WF防御 | 200,000+ traces | WTF-PAD / obfs4 / Front | 2024–2025 |

### 4.2 基线方法

| 攻击 | 输入特征 | 模型结构 |
|---|---|---|
| AWF | 包方向序列 | CNN |
| DF | 包方向序列 | CNN |
| BAPM | 包方向序列 | Transformer |
| ARES | 包方向序列 | Transformer |
| RF | 流量聚合特征 | CNN |
| NetCLR | 包方向序列 | CNN |
| Holmes | 流量聚合特征 | CNN |
| Tik-Tok | 包方向+时间戳序列 | CNN |
| Var-CNN | 包方向+时间戳+大小序列 | CNN |
| UAF | 包方向+时间戳序列 | CNN |

### 4.3 评估指标

Accuracy, Precision, Recall, F1-score（5-fold交叉验证）

## 5. 核心实验结果

### 5.1 漂移量化分析（Energy Distance）

| 漂移场景 | 关键发现 |
|---|---|
| 时间漂移 | Day 270时top 20%网站的最小energy distance达5.68 |
| 浏览行为漂移 | 40%+网站的energy distance超过5.4 |
| Tor版本漂移 | 0.4.5→0.4.8距离8.8，版本差异越大漂移越严重 |
| 网络条件漂移 | 影响相对较小，SG↔UK距离约2.4 |

### 5.2 时间漂移性能（F1-score %）

| 攻击 | Day 14 | Day 30 | Day 90 | Day 150 | Day 270 |
|---|---|---|---|---|---|
| AWF | 48.84 | 45.36 | 37.49 | 32.21 | 28.64 |
| BAPM | 62.08 | 56.28 | 46.75 | 41.89 | 35.98 |
| ARES | 68.82 | 64.17 | 54.05 | 47.43 | 43.48 |
| DF | 71.94 | 65.79 | 55.24 | 48.91 | 44.48 |
| NetCLR | 72.71 | 66.92 | 55.81 | 49.03 | 43.92 |
| Tik-Tok | 77.89 | 72.36 | 60.87 | 52.56 | 46.58 |
| Var-CNN | 79.77 | 74.30 | 63.14 | 55.68 | 50.84 |
| RF | 87.63 | 81.62 | 72.02 | 66.25 | 59.57 |
| **Proteus** | **92.53** | **91.18** | **90.65** | **86.32** | **82.27** |

**关键发现**：Proteus在Day 270时F1达82.27%，而所有基线均低于60%。漂移时间越长，Proteus优势越明显。

### 5.3 网络条件漂移性能（F1-score %）

| 攻击 | SG | JP | USA | DE | UK |
|---|---|---|---|---|---|
| AWF w/o | 52.15 | 43.78 | 43.21 | 30.63 | 32.59 |
| AWF w/ Proteus | 54.25 | 46.87 | 44.96 | 31.59 | 35.87 |
| RF w/o | 88.87 | 87.45 | 83.10 | 20.85 | 17.38 |
| RF w/ Proteus | 90.63 | 90.98 | 92.64 | 81.66 | 84.60 |

**关键发现**：RF在DE/UK上性能暴跌（20.85%/17.38%），Proteus将其恢复至81.66%/84.60%（相对提升386.77%）。

### 5.4 浏览行为漂移性能（F1-score %）

| 攻击 | 首页 | 子页面 |
|---|---|---|
| RF | 89.00 | 44.76 |
| Proteus | 91.18 | 55.24 |

**关键发现**：子页面场景下基线F1平均下降57.32%，Proteus相对提升78.35%。

### 5.5 与漂移自适应基线对比（F1-score %）

| 方法 | Day 0→270 | Tor 0.4.8→0.4.5 | SG→DE | 首页→子页面 |
|---|---|---|---|---|
| UAF | 50.31 | 51.15 | 57.33 | 36.50 |
| Holmes | 54.31 | 55.62 | 29.43 | 38.82 |
| **Proteus** | **82.27** | **88.28** | **81.66** | **55.24** |

### 5.6 开放世界时间漂移（F1-score %）

| 攻击 | Day 14 w/o → w/ | Day 270 w/o → w/ |
|---|---|---|
| AWF | 46.30 → 49.35 | 26.52 → 30.27 |
| ARES | 67.88 → 76.97 | 26.42 → 54.99 |
| RF | 85.97 → 88.23 | 36.83 → 73.94 |

**关键发现**：开放世界中Proteus的增强效果更显著（Day 270 ARES提升108.14%）。

### 5.7 消融实验（270天漂移，F1-score %）

| 配置 | Precision | Recall | F1 |
|---|---|---|---|
| Base (RF) | 61.00 | 62.81 | 59.57 |
| + 特征分布对齐 | 65.16 | 68.12 | 65.51 |
| + 模型置信度增强 | 77.11 | 77.02 | 76.74 |
| + 自适应伪标签 | 76.86 | 79.97 | 76.01 |
| **Proteus（完整）** | **81.90** | **83.21** | **82.27** |

**关键发现**：三个模块均有贡献；模型置信度增强贡献最大（+28.82%）；三模块组合效果最优（+38.11%）。

### 5.8 与有监督微调对比（NetCLR，F1-score %）

| 方法 | Day 30 | Day 90 | Day 150 | Day 270 |
|---|---|---|---|---|
| Base | 66.92 | 55.81 | 49.03 | 43.92 |
| 有监督微调 | 67.87 | 62.33 | 54.96 | 56.79 |
| Proteus | 70.58 | 63.05 | 56.16 | 52.71 |
| 有监督+Proteus | 74.02 | 71.71 | 61.07 | 63.40 |

**关键发现**：短期漂移Proteus优于有监督微调；长期漂移有监督微调更优但不切实际（需标注）；两者结合效果最佳。

### 5.9 WF防御下的性能（F1-score，270天漂移）

| 攻击 | WTF-PAD w/o | WTF-PAD w/ Proteus | 提升 |
|---|---|---|---|
| RF | ~52 | ~81 | +56.29% |
| ARES | ~55 | ~77 | +39.90% |

obfs4下Proteus平均F1提升66.48%；Front防御下平均F1提升48.1%。

### 5.10 多标签浏览（F1-score %）

| 方法 | 20%重叠 | 80%重叠 |
|---|---|---|
| RF | 51.29 | 48.52 |
| RF + MMD | 58.21 | 54.67 |
| RF + Proteus | 81.11 | 73.62 |

### 5.11 延迟分析

集成Proteus后平均延迟增加约1.5ms（RTX 4090 GPU）。实际部署中可先识别网站，再用Proteus微调模型，不影响识别延迟。

## 6. 技术贡献与创新点

1. **首个自适应WF攻击框架**：无需标签，仅利用无标注漂移流量在攻击阶段持续微调
2. **三模块协同设计**：MMD特征对齐 + 熵优化置信度增强 + GMM伪标签，形成正反馈循环
3. **动态带宽高斯核**：自适应调整核带宽以应对不同类型漂移
4. **全面的漂移评估**：覆盖6种漂移场景，350,000+真实Tor trace，是迄今最全面的Tor流量漂移评估
5. **即插即用**：可与现有任意DL-based WF攻击集成

## 6.1 学习与应用（复现要点）

- **开源状态**：笔记记录论文声明已开源，但本地材料未给出可核验的仓库 URL；保留为“URL 未明确”。
- **复现输入**：需要一套已有的 WF 基础模型、源域有标签流量，以及攻击阶段可持续获取的无标签漂移流量；论文覆盖时间、Tor 版本、网络地点、浏览行为和防御条件等漂移来源。
- **复现流程**：先提取源域与漂移域特征，计算动态带宽 MMD；再执行熵最小化并保持 batch 多样性；用 GMM 对熵分布建模、筛选可靠伪标签，最后进行在线微调。
- **复现重点**：必须保持“无标签漂移流量”这一威胁模型；有监督微调只能作为对照，不能替代 Proteus 的主设置。需要同时报告闭世界、开放世界、长期漂移、跨网络条件和防御条件，避免只报告单一时间点结果。
- **迁移价值**：三模块可迁移到其他加密流量域适应任务，但其有效性依赖目标域存在足够的无标签样本以及源域/目标域仍有可对齐的行为结构；论文未证明对任意新协议或任意大幅内容变化都有效。

## 7. 局限性与未来方向

| 局限 | 说明 |
|---|---|
| 计算开销 | 需持续微调模型，增加计算成本 |
| 复杂漂移 | 对网站模板/内容大幅更新等复杂漂移尚未验证 |
| 数据规模依赖 | 无标注流量规模影响增强效果（40网站仅+3.71%，100网站+29.88%） |
| 对抗鲁棒性 | 未考虑对抗性机器学习攻击（adversarial ML可能破坏原始-漂移流量关系学习） |

**未来方向**：
- 对对抗性ML攻击的防御
- 更复杂漂移场景的验证
- 与有监督微调的更优结合策略

## 8. 对后续研究的启示

1. **流量漂移是WF攻击实际部署的核心瓶颈**：270天后所有基线F1降至60%以下，说明静态模型无法长期使用
2. **无监督自适应是可行路径**：Proteus证明无需标签即可有效适应漂移，为[[few-shot-traffic-learning]]提供了新范式
3. **特征分布对齐在WF领域有效**：MMD等域适应技术可直接应用于加密流量分析
4. **WF防御与WF攻击的军备竞赛新维度**：流量漂移既影响攻击也影响防御，需重新评估防御的实际效果
5. **对[[traffic-representation-learning]]的启示**：聚合特征（如RF使用）在漂移下更稳定，但需要自适应机制

## 9. 与其他工作的关系

| 相关工作 | 关系 |
|---|---|
| DF (Sirinam 2018) | 基线攻击，Proteus可增强其性能 |
| NetCLR (Bahramali 2023) | 对比学习+数据增强方法，仍需少量标签，Proteus可进一步增强 |
| OnlineWF (Cherubin 2022) | 在线自适应方法，但依赖出口节点标注，Proteus使用入口节点无标注流量 |
| ARES (Deng 2023) | 鲁棒多标签WF攻击，未处理漂移 |
| RF (Shen 2023) | Proteus的默认基础模型，聚合特征在漂移下更稳定 |
| Holmes (Deng 2024) | 时空分布分析方法，对比基线 |
| UAF (Zhang 2023) | 无监督自适应WF，对比基线 |


## §14 深度分析复核与知识层同步（2026-11-03）

- **复核范围**：按 L3 深度分析要求核对方法动机、输入→处理→输出、公式/算法、方法对比、实验设计与指标、局限性、复现条件和迁移价值；详细内容保留在本文 §3–§13。
- **证据基线**：本文现有分析与 `02-parsed-markdown/2026-NDSS-Enhancing_Website_Fingerprinting_Attacks_against_Traffic_Drift.md` 配对使用；未在 MinerU 原文中明确的内容继续标为“论文未明确说明”，不补造代码、数据划分或额外结果。
- **证据边界**：本次更新只提升分析等级、补充可追溯入口并同步索引；本文已有数字和作者结论仍以 MinerU 原文定位为准，不自动升级为领域共识。
- **知识层入口**：[[04-concepts/website-fingerprinting]]、[[encrypted-traffic-analysis]]、[[survey-website-fingerprinting]]、[[traffic-representation-learning]]、[[few-shot-traffic-learning]]
- **状态**：`status: deep-analyzed`，`reading_level: L3`；如需把单条结论写入 Claims 或研究前沿，须另行完成来源定位、条件核验和反证检查。

## 2026-12-29　动机与叙事复核

### 3.4 问题发现路径（原文复核）

| 阶段 | 内容 | 证据来源 |
| --- | --- | --- |
| 现象观察 | 时间、版本与网络条件可能共同改变。 | 原文问题背景，[[00-inbox/PDFs/2026-NDSS-Enhancing_Website_Fingerprinting_Attacks_against_Traffic_Drift.pdf#page=1\|PDF 1]] |
| 痛点提炼 | 仅按间隔天数无法分离变化来源。 | 分析推断 |
| 问题转化 | 把漂移来源分组，比较基础模型和适配方案。 | 据图 6–7，另见第 13 页图 8重构 |
| 文献定位 | 无标签目标访问与完全未见目标不同，不能将防护和时间效应相加。 | 分析推断，范围限本研究 |

### 3.5 科学假设形成（原文复核）

| 假设 | 具体内容 | 推导依据 | 验证方式 |
| --- | --- | --- | --- |
| 可检验解释 | 同一漂移条件下，允许无标签适配时应比冻结方案更稳。 | 仅按间隔天数无法分离变化来源（分析推断） | 把漂移来源分组，比较基础模型和适配方案 |

| 假设 | 支撑范围 | 关键证据 | 位置 |
| --- | --- | --- | --- |
| 上述解释 | 无标签目标访问与完全未见目标不同，不能将防护和时间效应相加。 | 图 6 与图 7 区分版本等偏移，图 8 另考察 WTF-PAD 条件。 | [[00-inbox/PDFs/2026-NDSS-Enhancing_Website_Fingerprinting_Attacks_against_Traffic_Drift.pdf#page=10\|PDF 10]] 图 6–7，另见第 13 页图 8 |

### 13 写作叙事与故事线分析（原文复核）

#### 13.1 论文主线故事线

时间、版本与网络条件可能共同改变。仅按间隔天数无法分离变化来源。作者的转折在于把漂移来源分组，比较基础模型和适配方案。以下按论证功能归纳，属于分析推断。

#### 13.2 章节叙事功能

| 章节 | 叙事功能 | 承担的角色 | 关键转折点 |
| --- | --- | --- | --- |
| 开篇 | 确定问题范围 | 现象驱动 | 时间、版本与网络条件可能共同改变 |
| 方法与论证 | 建立判断标准 | 填补型 | 把漂移来源分组，比较基础模型和适配方案 |
| 结果与讨论 | 界定可引用范围 | 检查外推 | 无标签目标访问与完全未见目标不同，不能将防护和时间效应相加 |

#### 13.3 Gap 展开方式

| 缺口 | 具体内容 | 论证方式 | 位置 |
| --- | --- | --- | --- |
| 现象驱动 | 仅按间隔天数无法分离变化来源 | 从问题条件定位比较对象 | [[00-inbox/PDFs/2026-NDSS-Enhancing_Website_Fingerprinting_Attacks_against_Traffic_Drift.pdf#page=1\|PDF 1]]，分析推断 |

#### 13.4 实验叙事方式

| 实验环节 | 叙事功能 | 与主线的关系 |
| --- | --- | --- |
| [[00-inbox/PDFs/2026-NDSS-Enhancing_Website_Fingerprinting_Attacks_against_Traffic_Drift.pdf#page=10\|PDF 10]] 图 6–7，另见第 13 页图 8 | 原文观察 | 图 6 与图 7 区分版本等偏移，图 8 另考察 WTF-PAD 条件。 |

#### 13.5 写作风格与可迁移写法

| 维度 | 本文做法 | 可迁移的写作模式 |
| --- | --- | --- |
| 证据组织 | 图 6–7，另见第 13 页图 8 | 从偏移来源推进到适配，最后将防护作为独立的外推检查。 |

[[00-dashboard/deep-semantic-review|本轮语义复核索引]]
