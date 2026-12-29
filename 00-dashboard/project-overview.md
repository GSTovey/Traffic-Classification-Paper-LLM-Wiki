---
type: dashboard
purpose: project-quick-reference
created: "2026-05-27"
updated: "2026-12-28"
---

# Traffic_Papers 项目全景速览

[[signoff-20261228|2026-12-28 最终签审]] · [[deep-semantic-review|2026-12-29 深读笔记复核]]。旧数量与待审记录按当时版本保留。

[[00-dashboard/research-workbench|研究工作台]] · [[09-claims/evidence-review-20261228|命题复核与停用项]] · [[00-dashboard/iteration-20261228|全库迭代验收]]

> **用途**：任何智能体（Claude / Claudian / 其他 LLM）在首次接触本知识库时，阅读本文档即可在 2 分钟内完成上下文对齐。避免重复探索、遗漏关键信息。

---

## 1. 一句话定位

正式判断从 [[proposition-index|命题索引]] 和 [[12-research-fronts/index|前沿快照]] 进入。[[front-review-2026-11-18|七条前沿原文复核]] 记录证据出处、签审结果与缺口。


Traffic_Papers 是一个基于 Obsidian 的**网络流量安全研究论文知识库**，当前收录 369 篇标准论文笔记（其中 156 篇标注为 L3/L4 深度分析），服务于综述写作、项目申报、方法比较和实验复现。

---

## 2. 三层架构

```
┌─────────────────────────────────────────────────────────┐
│  第三层：知识沉淀层（04–10）                               │
│  概念页·方法页·任务页·综述页·对比表·Claims·输出             │
├─────────────────────────────────────────────────────────┤
│  第二层：论文笔记层（03）                                  │
│  369 篇结构化中文笔记（156 篇标注 L3/L4）    │
├─────────────────────────────────────────────────────────┤
│  第一层：原始资料层（00–02）                               │
│  PDF 原文 → MinerU API 解析 → 整理后 Markdown             │
└─────────────────────────────────────────────────────────┘
```

**关键原则**：论文主笔记不复制 MinerU 原文；每篇新论文入库时需判断是否更新知识沉淀层。

---

## 3. 目录速查

| 目录 | 内容 | 当前数量 | 快速定位场景 |
|------|------|----------|-------------|
| `00-inbox/PDFs/` | 论文 PDF 原文 | 369 篇 | 查原文、定位引用 |
| `01-mineru-output/` | MinerU 原始解析（已 gitignore） | 按论文目录保存 | 调试解析问题 |
| `02-parsed-markdown/` | 整理后的 MinerU Markdown | 369 份 | 机器可读原文 |
| `03-paper-notes/` | **结构化论文笔记**（核心） | 369 篇（156 篇标注 L3/L4） | 论文分析、证据追踪 |
| `04-concepts/` | 概念页 | 14 个 | 理解领域概念 |
| `05-methods/` | 方法页 | 10 个 | 方法对比、技术选型 |
| `06-tasks/` | 任务页 | 9 个 | 任务定义、输入输出 |
| `07-surveys/` | 综述页 | 5 个 | 综述写作素材 |
| `08-comparisons/` | 对比表（含开源注册表） | 5 个 | 横向比较、代码追踪 |
| `09-claims/` | 命题与跨论文关系 | 2 个现行入口，另有历史档案、迁移清单和审核稿 | 追溯依据与适用条件 |
| `10-outputs/` | 草稿、报告、复现笔记、关键图 | 7 个子目录 | 写作产出 |
| `00-dashboard/` | 导航、队列、地图、日志 | 见首页 | 项目状态总览 |
| 12–16 | 前沿、数据集、协议、特征与问题 | 13 + 10 + 8 + 9 + 6 | [[research-workbench\|从问题进入]] |

---

## 4. 重点研究方向

| 方向 | 相关页面 | 核心论文数 |
|------|----------|-----------|
| 加密流量分析与分类 | [[encrypted-traffic-analysis]], [[04-concepts/traffic-classification]] | 15+ |
| 流量表征学习与基础模型 | [[traffic-representation-learning]], [[traffic-foundation-model]] | 10+ |
| 网站指纹（攻防） | [[04-concepts/website-fingerprinting]] | 8+ |
| 恶意/异常流量检测 | [[04-concepts/malicious-traffic-detection]], [[04-concepts/anomaly-detection]] | 8+ |
| 少样本/开放集学习 | [[few-shot-traffic-learning]] | 5+ |
| 隧道检测与匿名通信 | [[04-concepts/tunnel-detection]] | 5+ |
| 应用指纹识别 | [[app-fingerprinting]] | 3+ |

---

## 5. 深度分析论文（当前 156 篇 L3/L4；以下保留历史批次清单）

这些论文已完成公式推导、消融实验、跨论文关联分析（400–800 行/篇）：

### 第一批（2026-05-27，14 篇）

| 论文 | 会议 | 主题 |
|------|------|------|
| SoK: Decoding the Enigma | S&P 2025 | 12 种分类器系统化评估 |
| The Sweet Danger of Sugar | SIGCOMM 2025 | 揭示表征学习评估漏洞 |
| MM4flow | CCS 2025 | 多模态预训练流量模型 |
| Training with Only 1.0‰ | CCS 2025 | 极端少样本 + 跨模态融合 |
| Swallow | CCS 2025 | 迁移鲁棒网站指纹攻击 |
| SmartDetector | TIFS 2025 | 对比学习恶意流量检测 |
| ET-BERT | WWW 2022 | 预训练 Transformer 流量分析 |
| YaTC | AAAI 2023 | 掩码自编码器流量 Transformer |
| AN-Net | WWW 2024 | 抗噪声匿名流量分类 |
| Flowprint | NDSS 2020 | 半监督移动应用指纹 |
| Palette | S&P 2024 | 实时网站指纹防御 |
| RF (Subverting WF) | USENIX 2023 | 突破网站指纹防御 |
| Proxy Fingerprinting | USENIX 2024 | TLS 握手指纹识别 |
| FEC-OSL | TIFS 2026 | 开放集半监督分类 |

### 第二批（2026-06-09，26 篇 CCF A 级）

| 论文 | 会议 | 主题 |
|------|------|------|
| Deep Fingerprinting | CCS 2018 | CNN 网站指纹攻击 |
| Whisper | CCS 2021 | 频域恶意流量检测 |
| Point Cloud Malicious Detection | CCS 2023 | 点云分析恶意流量 |
| Tunneled Flooding Detection | CCS 2024 | 隧道洪泛流量检测 |
| Training Robust Classifiers | CCS 2025 | MAML 元学习动态条件 |
| Robust Multi-tab WF | S&P 2023 | 多标签网站指纹攻击 |
| TrafficFormer | S&P 2025 | 高效预训练流量模型 |
| Unknown Malicious Traffic | NDSS 2023 | 流量交互图未知恶意检测 |
| Fine-grained Webpage Fingerprinting | NDSS 2024 | 大规模细粒度 WF |
| Low-quality Training Data Detection | NDSS 2024 | 低质量数据鲁棒检测 |
| Black-Box Evasion Attack | NDSS 2026 | 黑盒逃逸攻击 |
| CertTA | USENIX 2025 | 认证鲁棒性流量分析 |
| FlowPic | INFOCOM 2019 | 图像化流量分类 |
| MIETT | AAAI 2025 | 多实例加密流量 Transformer |
| FlowRefiner | NeurIPS 2025 | 抗标签噪声分类框架 |
| Wedjat | KDD 2025 | 因果分析逃逸攻击检测 |
| Traffic-Explainer | KDD 2026 | 流量分类可解释性框架 |
| DecETT | WWW 2025 | 加密隧道应用指纹 |
| DApp GNN | TIFS 2021 | GNN 去中心化应用识别 |
| FG-SAT | TIFS 2025 | 流量图环境迁移分类 |
| ASNet | TIFS 2025 | 无需预训练的 SOTA 分类 |
| FEC-OSL | TIFS 2026 | 开放集半监督分类 |
| MT-DEGCL | TIFS 2026 | 多任务双嵌入图对比学习 |
| LEXNet | SIGKDD 2023 | 轻量可解释 CNN 分类 |

### 第三批（2026-06-10，6 篇；其中 2 篇已正式发表）

| 论文 | 年份 | 主题 |
|------|------|------|
| NetMamba | ICNP 2024 | 单向 Mamba 预训练流量分类 |
| TrafficGPT | arXiv 2024 | GPT-style 自回归流量分类+生成 |
| STAR | INFOCOM 2026 | 零样本 HTTPS 网站指纹 |
| NetMamba+ | arXiv 2026 | Mamba+Flash Attention+多模态+OOD |
| TrafficMoE | arXiv 2026 | 异质性 MoE 加密流量分类 |
| Bias in the Shadows | arXiv 2026 | 捷径学习检测与评估批判 |

### 第四批（2026-08-17，15 篇）

| 论文 | 会议 | 主题 |
|------|------|------|
| MH-Net | AAAI 2025 | 多视图异构图加密流量分类 |
| SuperFE | EuroSys 2025 | 可扩展灵活特征提取器 |
| SketchFeature | NDSS 2025 | 数据平面逐流特征提取 |
| WF-A2D | TIFS 2025 | 非对称对抗 WF 防御（开销 1.81%） |
| DTPN | WSDM 2025 | 扩散模型净化攻击样本 |
| FMWF (Beyond Single Tabs) | WWW 2025 | 少样本多标签页 WF 攻击 |
| FP-Rainbow | WWW 2025 | 浏览器配置指纹识别 |
| HOLMES & WATSON | WWW 2025 | HTTP 版本并行性 WF |
| Browser FP First Evidence | WWW 2025 | 浏览器指纹在线追踪实证 |
| Decompose to Understand | INFOCOM 2026 | 频域解耦异常检测 |
| Beyond RTT | NDSS 2026 | 对抗鲁棒住宅代理检测 |
| LitCVit | TIFS 2026 | 轻量自监督视觉 Transformer 恶意检测 |
| TrapFlow | TIFS 2026 | 动态后门学习 WF 防御 |
| Securitas | NSDI 2026 | 网内混淆防御（带宽开销 6.21%） |
| Proteus | WWW 2026 | 低开销网内恶意流量检测 |

### 第五批（2026-09-19，12 篇）

| 论文 | 会议 | 主题 |
|------|------|------|
| ECHO (Non-uniformity) | ICNP 2025 | 非均匀分组 + 特征集成的加密流量分类 |
| CDWF | IWQoS 2026 | 跨域多标签页少样本网站指纹 |
| Tor Genuine Traces | PAM 2026 | 真实 Tor 流量测量与 WF 数据集重评估 |
| MambaTIG | TDSC 2026 | 选择性状态空间掩码的快速鲁棒加密流量检测 |
| BPF-DAG | TIFS 2026 | 动态属性图融合字节-包-流特征分类 |
| Data-Efficient Cross-Domain WF | TIFS 2026 | 无监督域适配的跨域少样本 WF |
| Graph-Based CLC | TIFS 2026 | 图对比学习 + 聚类的开放世界加密流量分类 |
| Stinger | TIFS 2026 | 投毒包序列的轻量级 WF 防御 |
| HyTMTC | TNSM 2026 | Transformer-Mamba 混合预训练多场景分类 |
| Motion in the Clear | USENIX 2026 | 从网络流量重建 VR 用户行为 |
| Few-shot Multi-tab WF | USENIX 2026 | 实用少样本多标签页网站指纹 |
| Tracegram | USENIX 2026 | 时序感知多实例学习的 trace 级流量分析 |

**跨论文关联链**：
- **预训练演进线**：ET-BERT → YaTC → MM4flow → TrafficFormer → MIETT → Sweet Danger → SoK
- **SSM 演进线**：NetMamba → NetMamba+（参数量仅 Transformer 1/85，性能接近）
- **MoE 架构线**：TrafficMoE（异质路由） ↔ DAIR-FedMoE（联邦 MoE）
- **无需预训练线**：ASNet（WSA+CSS 领域适配） vs 预训练阵营
- **恶意检测对比线**：SmartDetector ↔ tFusion (1‰ Samples) ↔ Whisper ↔ Point Cloud
- **WF 攻防演进链**：Deep Fingerprinting → RF → Swallow（攻击） ↔ Palette（防御） ↔ STAR（零样本） ↔ Robust Multi-tab WF ↔ Fine-grained WF
- **逃逸攻击线**：Black-Box Evasion ↔ Wedjat（因果分析） ↔ CertTA（认证鲁棒性）
- **评估批判三角**：SoK（虚假繁荣） ↔ Sweet Danger（评估泄漏） ↔ Bias in the Shadows（捷径学习）
- **流量生成线**：TrafficGPT（分类+生成） ↔ Talk Like a Packet（基础模型）
- **多标签页 WF 线（2026-09 批）**：FMWF → CDWF → Few-shot Multi-tab WF → Data-Efficient Cross-Domain WF
- **Mamba 扩展线（2026-09 批）**：NetMamba → NetMamba+ → MambaTIG → HyTMTC（Transformer-Mamba 混合）
- **VR/隐私推断线（2026-09 批）**：Motion in the Clear（VR 行为重建） + Tracegram（trace 级多实例学习）

---

## 6. 105 条表格化 Claims（使用前核对对应证据与范围）

> **历史摘录。** 当前判断请查阅 [[proposition-index]]、[[contradictions]] 及对应前沿。

> 完整列表见 [[claims-index]]。以下为最高价值的 6 条：

1. **数据集虚假繁荣**：ISCXVPN2016 含 98.9% 未加密流量，USTC-TFC2016 含 94.7%，多数 DL 分类器的高准确率来自对未加密内容的学习（SoK 2025）
2. **SII 过拟合**：匿名化 MAC/IP/端口后 ET-BERT 准确率从 0.96 暴跌至 0.51（SoK 2025）
3. **评估泄漏**：per-packet split 下 ET-BERT F1=96.8%，per-flow split + frozen encoder 下 F1=6.7%（Sweet Danger 2025）
4. **浅层模型仍优**：正确评估下，RF + 手工特征 > 所有深度表征学习模型（Sweet Danger 2025）
5. **多模态突破**：packet length + payload 双模态预训练，加密隧道网站识别准确率提升 84%（MM4flow 2025）
6. **流量似图像非语言**：最优 mask ratio 90%（远高于 NLP 的 <20%），说明流量数据存在大量信息冗余（YaTC 2023）

---

## 7. 18 组关键矛盾（Research Gap 来源）

> **历史摘录。** 当前判断请查阅 [[proposition-index]]、[[contradictions]] 及对应前沿。

> 完整列表见 [[contradictions]]。以下为核心冲突：

| 冲突 | 焦点 | 核心分歧 |
|------|------|----------|
| ET-BERT vs Sweet Danger | 加密 payload 可学性 | ET-BERT 声称可学，Sweet Danger 证明是数据泄漏 |
| SoK vs DL 论文群 | DL vs 传统 ML | SoK 认为 DL 高准确率是虚假繁荣，DL 论文声称自动特征学习更优 |
| DF vs Palette | WF 攻防 | DF 声称攻破防御，Palette 证明新防御可抵御 |
| ET-BERT vs Sweet Danger | 数据集划分 | per-packet split 导致数据泄漏，per-flow split 下 F1 从 96.8% 降至 6.7% |
| MM4flow vs Sweet Danger | 表征学习价值 | TB 级预训练突破 vs 正确评估下浅层模型仍占优 |
| 多数论文 vs Sweet Danger | 评估指标 | micro F1 偏向多数类，掩盖少数类性能，差距可达 30%+ |
| SoK vs ET-BERT | 信息来源本质 | SoK 证明仅头部信息有效，ET-BERT 声称 payload 字节模式可学 |
| Palette vs Swallow | 防御鲁棒性 | Palette 声称可抵御 SOTA 攻击，Swallow 证明自适应攻击仍可部分攻破 |
| ASNet vs 预训练阵营 | 预训练必要性 | ASNet 无预训练达 SOTA（WSA+CSS），ET-BERT 去预训练 F1 降 37.57% |

---

## 7.5 开源代码生态概览

> 完整注册表见 [[open-source-registry]]。

| 类别 | 数量 | 说明 |
|------|------|------|
| 已确认公开产物（本库论文） | 101 | 包括代码、数据、权重入口与部分代码备份，按各条发布范围引用 |
| 计划开源/待确认 | 9 | Swallow、ByteDance、TrustWI、DawnGuard 等 |
| 高频基线无开源地址 | 20+ | AppScanner (10+ 篇)、TSCRNN (7+ 篇)、CUMUL (5+ 篇) 等 |
| 第三方参考工具 | 16 | JA3、Kitsune、混淆协议等 |

**复现提示**：高频基线如 AppScanner、TSCRNN、CUMUL 等虽被广泛对比，但均无开源代码。复现这些方法需参考原论文自行实现或寻找第三方复现。

---

## 8. 当前已知质量问题

> 下表为 2026 年 6 月历史记录。现行结构审计见 [[research-capability-audit]]。

> 完整报告见 [[quality-check-report]]

| 问题类型 | 严重程度 | 数量 | 状态 |
|----------|----------|------|------|
| 断裂 wikilinks | 高 | ~300 → 0 条 | **已全部修复**（2026-06-09） |
| 旧格式 frontmatter | 高 | 13 篇 | **已修复**（2026-06-03） |
| 缺少 PDF/MinerU 路径 | 高 | 9 篇 | **已修复**（2026-06-03） |
| 概念/方法页面不足 | 中 | 13 个待创建 | 按需创建 |
| 实验章节薄弱 | 中 | 2 篇 | **已修复**（2026-06-03） |

**剩余工作**：
1. 创建 13 个待扩展概念/方法页面（meta-learning, attention-mechanism, autoencoder 等）— 列表已转为纯文本，待创建后恢复为 wikilink

---

## 9. 论文入库流程（17 步）

> 详细规范见 AGENTS.md。推荐使用一键入库管道 `templates/claudian-prompts/06-ingest-pipeline.md` 自动执行全部步骤。

```
0.  去重检查（读取 paper-registry.md，DOI/标题/作者三轮匹配）
1.  确认 PDF 在 00-inbox/PDFs/
2.  确认 MinerU Markdown 在 02-parsed-markdown/
3.  读取 MinerU Markdown
4.  检查 MinerU 抽取质量
5.  生成论文主笔记到 03-paper-notes/（使用 paper-note-template.md）
6.  在主笔记中链接 PDF 和 MinerU Markdown
7.  判断是否更新概念页（04-concepts/）
8.  判断是否更新方法页（05-methods/）
9.  判断是否更新任务页（06-tasks/）
10. 判断是否更新综述页（07-surveys/）
11. 判断是否更新对比表（08-comparisons/）
12. 判断是否更新开源注册表（08-comparisons/open-source-registry.md）
13. 判断是否更新 Claims（09-claims/）
14. 更新 paper-registry.md（追加一行）
15. 更新 reading-queue.md（追加一行）
16. 更新 00-dashboard/index.md
17. 更新 00-dashboard/log.md
```

**去重说明**：步骤 0 读取 `paper-registry.md`，通过 DOI 精确匹配（置信度 100%）、标题关键词匹配（≥70% 重叠 = 高置信度）、作者+年份+venue 交叉验证三轮匹配检测重复。疑似重复时暂停等待用户确认。

**论文处理等级**：

| 等级 | 含义 | 适用场景 |
|------|------|----------|
| L1 | 快速入库 | 扫描性文献，仅基础信息 |
| L2 | 标准阅读 | 普通相关论文（默认） |
| L3 | 深度方法分析 | 核心论文，含公式/消融/关联 |
| L4 | 复现导向 | 准备复现的论文，含代码结构/工程风险 |

---

## 10. 论文笔记标准结构

每篇论文笔记包含 14 个章节（深度分析论文扩展至 §3.4/§3.5/§13/§14）：

| 章节 | 内容 |
|------|------|
| Frontmatter | YAML 元数据（20 个标准字段） |
| §0 基础信息 | 作者/年份/会议/方向/方法/数据集 |
| §1 一句话总结 | 核心贡献速记 |
| §2 摘要翻译 | 原文 + 中文翻译 |
| §3 方法动机 | 为什么提出、痛点、核心直觉 |
| §3.4 问题发现路径 | 深度分析论文：4 行表格追溯研究起点 |
| §3.5 科学假设形成 | 深度分析论文：假设验证设计 |
| §4 方法设计 | Pipeline、模块、公式、优缺点 |
| §5 与其他方法对比 | 创新点、适用场景、对比表 |
| §6 实验表现 | 数据集、Baseline、指标、关键结果 |
| §7 学习与应用 | 开源、复现步骤、迁移价值 |
| §8 总结 | 核心思想 + 速记版 Pipeline |
| §9 知识链接 | 概念/方法/任务/综述/对比表 |
| §10 证据记录 | 关键观点 + 论文依据 + 位置 |
| §11–12 原始资料 & 后续问题 | PDF/MinerU 路径 + 开放问题 |
| §13 写作叙事分析 | 深度分析：5 小节（叙事结构/论证策略/图表设计/写作质量/借鉴价值） |
| §14 跨论文关联 | 深度分析：与相关论文的具体关联点 |

---

## 11. 文件命名规范

| 类型 | 格式 | 示例 |
|------|------|------|
| PDF | `year-firstauthor-shorttitle.pdf` | `2024-zhang-encrypted-traffic-classification.pdf` |
| MinerU MD | `year-firstauthor-shorttitle.raw.md` | `2024-zhang-encrypted-traffic-classification.raw.md` |
| 论文笔记 | `year-firstauthor-shorttitle.md` | `2024-zhang-encrypted-traffic-classification.md` |
| 概念/方法/任务 | `kebab-case.md` | `encrypted-traffic-analysis.md` |

---

## 12. 写作硬规则

1. 使用中文（保留英文专业术语）
2. 不编造论文中没有的信息
3. 不确定内容标注 `unknown` 或"论文未明确说明"
4. 区分：论文明确证明 > 论文声称 > 合理推断 > 不确定
5. 方法必须讲清输入→处理→输出
6. 实验必须记录数据集、Baseline、指标、关键结果
7. 不把完整 MinerU Markdown 复制进论文笔记
8. Claims 必须有证据来源

---

## 13. 快速导航：按场景

### 场景 A：我要写综述
1. 读 [[survey-encrypted-traffic-analysis]] 或对应综述页
2. 查 [[proposition-index]] 的正式命题、适用范围和证据 ID
3. 查 [[contradictions]] 找研究 Gap
4. 查 [[method-comparison-table]] 和 [[dataset-comparison-table]]
5. 查 [[open-source-registry]] 了解开源生态和高频基线的代码可用性
6. 进入具体论文笔记的 §5（对比）和 §10（证据）

### 场景 B：我要对比方法
1. 查对应方法页（`05-methods/`）
2. 查 [[method-comparison-table]]
3. 查 [[open-source-registry]] 确认方法是否有开源代码
4. 查相关论文笔记的 §4（方法设计）和 §6（实验）

### 场景 C：我要复现一篇论文
1. 找到论文笔记，确认 reading_level ≥ L3
2. 查 [[open-source-registry]] 获取代码仓库地址
3. 查 §7（学习与应用）的复现步骤和超参数
4. 查 §4（方法设计）的详细 Pipeline
5. 如需 L4 级分析，使用 `templates/claudian-prompts/04-reproduction-analysis.md`

### 场景 D：我要找 Research Gap
1. 读 [[contradictions]] 的 18 组冲突
2. 读 [[open-questions]] 的 16 条开放问题
3. 按 [[contradictions]] 核对条件差异、反证与证据缺口

### 场景 E：我要入库新论文（推荐一键流程）
1. 将 PDF 放入 `00-inbox/PDFs/`
2. 使用 `templates/claudian-prompts/06-ingest-pipeline.md` 一键完成：
   - 自动去重检查（读取 [[paper-registry]] 比对 DOI/标题/作者）
   - 自动 MinerU 解析
   - 自动生成论文笔记
   - 自动更新全部知识层（概念/方法/任务/综述/对比表/开源注册表/Claims）
   - 自动更新全局索引（paper-registry、reading-queue、index、log）
3. 分步方式（备选）：
   - `templates/claudian-prompts/00-check-duplicate.md` → 去重
   - `templates/claudian-prompts/01-ingest-paper.md` → 笔记生成
   - `templates/claudian-prompts/02-update-knowledge-base.md` → 知识层更新

### 场景 F：我要检查知识库质量
1. 读 [[quality-check-report]] 了解当前问题
2. 使用 `templates/claudian-prompts/05-quality-check.md` 执行检查

---

## 14. 工具链

| 工具 | 用途 | 配置位置 |
|------|------|----------|
| MinerU API | PDF → 结构化 Markdown | `scripts/mineru_batch_parse.py` |
| Claude Code | AI 辅助笔记生成 | `AGENTS.md`（规范）|
| Claudian | Obsidian 内 AI 助手 | `.claudian/claudian-settings.json` |
| Obsidian + Dataview | 知识管理与查询 | `.obsidian/` |
| Paper Note Template | 论文笔记结构 | `templates/paper-note-template.md` |
| Claudian Prompts | 8 种标准化工作流 | `templates/claudian-prompts/00–07` |
| Paper Registry | 论文去重索引 | `00-dashboard/paper-registry.md` |

---

## 15. 版本与时间线

| 时间 | 事件 |
|------|------|
| 2026-05-27 | 知识库框架创建、目录结构建立 |
| 2026-05-27 | 50 篇 PDF 通过 MinerU 批量解析 |
| 2026-05-27 | 50 篇结构化论文笔记批量生成 |
| 2026-05-27 | 目录命名统一（连字符风格）、旧目录清理 |
| 2026-05-27 | Dashboard 更新、知识页补充至 34 个 |
| 2026-05-27 | 断链清理（~200+ 条）、LLM/多智能体内容移除 |
| 2026-05-27 | 14 篇重点论文深度分析（L3 级） |
| 2026-05-29 | 开源注册表创建、方法对比表增加开源列、知识层增至 35 个 |
| 2026-05-29 | 29 篇新论文批量入库（Papers2read），知识库总量增至 79 篇，开源注册表增至 26 个，方法对比表增至 26 个 |
| 2026-06-01 | 研究动机链与叙事分析结构迭代：新增 §3.4/§3.5/§13 模板，动机/叙事对比表 |
| 2026-06-03 | 全库质量检查：修复 frontmatter/pdf/mineru_md/断链/重复文件，对比表增至 5 个 |
| 2026-06-09 | 13 篇新论文入库（papers_temp），知识库总量增至 92 篇，开源注册表增至 30 个 |
| 2026-06-09 | 26 篇 CCF A 级论文深度分析（14→40 篇），Claims 增至 42 条，矛盾增至 9 组 |
| 2026-06-10 | 6 篇 arXiv 论文深度分析（40→46 篇），新增 SSM/MoE/零样本 WF/捷径学习方向 |
| 2026-06-21 | 6 篇 arXiv 论文入库（Multimodal Reasoning/PrismWF/Reality Check/ResAware/Inevitability/Treat Traffic Like Trees/Flow Semantics），知识库总量增至 147 篇，研究前沿体系建立（6 个前沿） |
| 2026-08-17 | 24 篇新论文入库（Aug_inbox），知识库总量增至 171 篇，Claims 增至 57 条，开源注册表增至 56 个，研究前沿全部更新（wf 7→16、payload 5→8 等） |
| 2026-09-19 | 89 篇新论文入库（incoming_papers 批次），知识库总量增至 260 篇，L3 深度论文增至 60 篇，Claims 增至 101 条，矛盾增至 17 组，开源注册表增至 91 个 |

---

## 16. 给智能体的特别说明

**你是谁？** 你正在操作一个 Obsidian 论文知识库，不是在写代码。所有输出都是 Markdown 笔记。

**最重要的事**：
- **不编造信息**。不确定就写 `unknown`。
- **不破坏已有内容**。先读再改，增量更新。
- **遵守 AGENTS.md**。这是你的操作手册。
- **中文为主**。专业术语保留英文。
- **用 `wikilink` 链接**。确保链接目标存在。
- **每次操作写日志**。追加到 `00-dashboard/log.md`。

**断链处理**：概念页和方法页中的 wikilinks 如指向不存在的页面，应转为纯文本（不保留 `[[]]` 语法），避免产生断裂链接。待对应页面创建后再恢复为 wikilink。详见 AGENTS.md §7。

## 2026-10-21：NestTor 正式晋升

[[03-paper-notes/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions|NestTor (TNSM 2026)]]：TNSM 2026，L3；[[factorized-detection]] 方法页已加入。2,300 流确认与 23,374 流 later 分开记录。个人区保留晋升记录，另两篇背景笔记不变。

## 2026-11-17　重点学术报告

新增 [[03-paper-notes/2026-COSINT-北邮时金桥|2026-COSINT-北邮时金桥]]，报告题目为《开放环境下的暗网隐蔽通联行为识别与关联溯源》。重点追踪 DHOR 低基率识别和 DHBCorr 大规模关联。54 页提取与原文已本地保存，四项主张以 `pending_review` 登记。当前资料类型为 342 篇标准论文及 1 份学术报告。


## 2026-11-18　批次入库（13 篇）

测量与遥测从 [[network-telemetry]]、[[network-traffic-measurement]] 和 [[streaming-telemetry-sketch]] 进入。本批证据与报告的联动在 [[03-paper-notes/2026-COSINT-北邮时金桥|COSINT 汇报]] 第 14 节，登记为待审。

## 2026-12-07　专题补充

本批新增开放世界流级分类、连续漂移适配、DNS 主机级检测和加密代理跨环境网站识别。浏览器设备指纹与网站访问识别的任务入口见 [[04-concepts/browser-fingerprinting]]。
