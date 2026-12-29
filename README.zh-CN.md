# Traffic Classification Paper Wiki

[English](./README.md)

公开版保留原文件路径，引用年份按正式题录。全库来源核验与索引再生成依赖本地完整资料。

基于 Obsidian 的**网络流量分类**、**加密流量分析**和**流量基础模型**研究论文知识库。收录 369 篇来自顶级会议/期刊（CCS、S&P、USENIX、NDSS、SIGCOMM、INFOCOM、AAAI、NeurIPS、TIFS、TSC、WWW、KDD 等）的结构化论文笔记，卷期题录年份为 2008–2027 年。

---

## 亮点

- **369 篇结构化论文笔记**，中英双语 frontmatter，含方法分析与证据追踪
- **156 篇深度分析论文**（L3/L4 级），含公式推导、消融实验、跨论文关联
- **04–09 层 45 个核心页面**（14 概念页、10 方法页、9 任务页、5 综述页、5 对比表及 2 证据索引）
- **13 个研究前沿**，均有签审快照，其中 5 个条件支持，8 个证据不足
- [研究工作台](00-dashboard/research-workbench.md)组织 10 个数据集、8 个评估协议、9 个特征专题和 6 个研究问题
- [正式命题复核](09-claims/evidence-review-20261228.md)覆盖 35 条签审记录。[最终签审](09-claims/signoff-20261228.md)以 CLM-0801 替代 CLM-0003。[52 篇语义复核](00-dashboard/deep-semantic-review.md)按实际内容定位问题、假设和论证。
- **跨论文创新点挖掘流程**，串联证据、共同假设、研究空白、反证、可证伪假设和研究排序
- **分层核验证据**，记录来源、实验条件、作者报告值及已签审的跨论文关系
- **105 个已确认公开的方法或数据产物**
- **参考文献库**含 387 条 BibTeX 和 370 条结构化 JSON 记录，已覆盖 369 篇注册论文，另保留历史引文
- **研究地图**按主题、方法和会议交叉索引

## 目录结构

```
Traffic_Papers/
├── 00-inbox/
│   └── PDFs/              # 标准论文与报告原文的归档位置
├── 01-mineru-output/       # MinerU 原始解析结果（已 gitignore，可重新生成）
├── 02-parsed-markdown/     # MinerU 解析后的 Markdown
├── 03-paper-notes/         # 结构化论文笔记（369 篇）★
├── 04-concepts/            # 概念页（14 个）★
├── 05-methods/             # 方法页（10 个）★
├── 06-tasks/               # 任务页（9 个）★
├── 07-surveys/             # 综述页（5 个）★
├── 08-comparisons/         # 对比表（5 个，含开源注册表）★
├── 09-claims/              # 观点与矛盾记录（2 个）★
├── 10-outputs/             # 草稿、报告、复现笔记（已 gitignore）
├── 12-research-fronts/     # 研究前沿追踪（13 个前沿 + 索引 + 模板）★
├── 13-datasets/
├── 14-evaluation-protocols/
├── 15-features/
├── 16-research-problems/
├── 00-dashboard/           # 阅读队列、研究地图、开放问题
├── bibliography.json       # 结构化引文元数据（370 条）
├── bibliography.bib        # LaTeX 可用 BibTeX 文件（可直接复制）
├── scripts/                # MinerU 批量解析 + 参考文献生成脚本
└── templates/              # 笔记模板
```

## 研究方向

| 方向 | 涵盖主题 |
|------|----------|
| **流量检测与分类** | 加密流量分类、恶意流量检测、异常检测、隧道检测 |
| **表征学习与基础模型** | 预训练范式（ET-BERT、YaTC、MM4flow）、多模态融合、对比学习 |
| **网站指纹** | 攻击（Deep Fingerprinting、Swallow）与防御（Palette、FRONT） |
| **少样本与开放集学习** | 元学习、半监督学习、开放集识别 |
| **应用指纹** | 移动应用识别、匿名流量分类（Tor、I2P） |
| **网络流式遥测** | 有界状态、查询处理、主动测量、流量矩阵及部署开销 |

## 深度分析论文列表

| 论文 | 会议 | 主题 |
|------|------|------|
| [FlowETC](03-paper-notes/2026-TON-FlowETC__Behavioral_Modeling_and_Adaptive_Decision_for_Encrypted_Traffic_Classification.md) | TON 2027 | 开放世界流级加密应用识别 |
| [AURORA-ETC](03-paper-notes/2026-TDSC-AURORA-ETC__Lifelong_Encrypted_Traffic_Classification_Through_Self-Supervised_Pretraining_and_AutoML-Guided_Adaptation.md) | TDSC 2026 | 漂移条件下的终身加密流量分类 |
| [RT-MD](03-paper-notes/2026-CCS-RT-MD__Host-Centric_Real-Time_Detection_of_Multi-Domain_DNS_Data_Exfiltration.md) | CCS 2026 | 可见 DNS 查询的主机级数据外泄检测 |
| [X-EPRINT](03-paper-notes/2026-TON-Learning_Invariant_Website_Fingerprints_Across_Heterogeneous_Encrypted_Proxy_Environments.md) | TON 2026 | 跨浏览器和代理的网站访问识别及隐私评估 |
| [Frequency-Domain Mixing](03-paper-notes/2026-CCS-Frequency-Domain_Mixing_Data_Augmentation_for_Malicious_Traffic_Detection.md) | CCS 2026 | 跨分布恶意流量二分类 |
| [ESPRESSO](03-paper-notes/2026-CCS-Brewing_Under_Pressure__More_Realistic_Tor_Flow_Correlation_Considering_Low_FPRs.md) | CCS 2026 | Tor 双侧流关联隐私风险评估 |
| [Firefox 指纹防护测量](03-paper-notes/2026-CCS-Large-Scale_Measurement_and_Real-World_Mitigation_of_Web_Browser_Fingerprinting_in_the_Wild.md) | CCS 2026 | 浏览器指纹唯一性测量与防护评估 |
| SoK: Decoding the Enigma | S&P 2025 | 12 种流量分类器系统化评估 |
| The Sweet Danger of Sugar | SIGCOMM 2025 | 颠覆表征学习现有结论 |
| MM4flow | CCS 2025 | 多模态预训练流量模型 |
| Training with Only 1.0‰ Samples | CCS 2025 | 跨模态融合 + 极端少样本 |
| Swallow | CCS 2025 | 迁移鲁棒网站指纹攻击 |
| SmartDetector | TIFS 2025 | 对比学习恶意流量检测 |
| ET-BERT | WWW 2022 | 预训练 Transformer 流量分析 |
| YaTC | AAAI 2023 | 掩码自编码器流量 Transformer |
| AN-Net | WWW 2024 | 抗噪声匿名流量分类 |
| Flowprint | NDSS 2020 | 半监督移动应用指纹 |
| Palette | S&P 2024 | 实时网站指纹防御 |
| RF | USENIX 2023 | 突破网站指纹防御体系 |
| Proxy Fingerprinting | USENIX 2024 | 封装 TLS 握手指纹识别 |
| FEC-OSL | TIFS 2026 | 开放集半监督分类 |
| [NestTor](03-paper-notes/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions.md) | TNSM 2026 | 分解式 Tor-over-Proxy 检测与纵向泄漏控制评估 |

## 使用方法

本仓库是一个 **Obsidian 知识库**。使用步骤：

1. 克隆本仓库
2. 在 [Obsidian](https://obsidian.md/) 中打开该文件夹作为知识库
3. 从 `00-dashboard/index.md` 开始浏览
4. 使用 `00-dashboard/reading-queue.md` 跟踪阅读进度
5. 使用 `00-dashboard/research-map.md` 按主题探索

## 工具与流程

- **PDF 解析**：[MinerU](https://github.com/opendatalab/MinerU) API 将 PDF 转为结构化 Markdown
- **笔记生成**：Claude Code（AI 辅助结构化笔记生成）
- **知识管理**：Obsidian + Dataview 插件
- **参考文献库**：`bibliography.bib` 有 387 条，`bibliography.json` 有 370 条；增量更新保留已有 BibTeX 条目，避免覆盖历史未同步项。
- **自动化工作流**：一键入库管道（去重 → 解析 → 笔记生成 → 知识层全量更新 → 参考文献更新 → README/AGENTS 同步）
- **去重方法**：五轮联合匹配（文件名 + 标题 + 摘要 + DOI + 作者/年份/venue）

## 工作流程

当新论文 PDF 加入知识库时，系统自动执行：

1. 与注册表中的论文做去重检查（文件名 + 标题 + 摘要 + DOI + 作者/venue）
2. 通过 MinerU API 解析 PDF（如 `MINERU_API_TOKEN` 未设置则暂停向用户索要）
3. 自动提取关键框架图（`extract_key_figures.py`）
4. 生成包含中英双语 frontmatter 的结构化论文笔记
5. 更新所有相关知识页面（概念、方法、任务、综述、对比表、观点索引）
6. 更新研究前沿证据链（如论文与活跃前沿相关）
7. 更新全局索引（论文注册表、阅读队列、仪表盘）
8. 更新 `bibliography.json` 并重新生成 `bibliography.bib`
9. 同步更新 README.md 和 AGENTS.md 统计数据

Git 提交和推送按用户授权执行。公开仓库包含知识页和可共享的关键图。部分原文、解析稿、个人论文及工作资料保存在本地知识库。

## 许可说明

本仓库包含用于研究目的的学术论文笔记。所有论文版权归原作者和出版方所有。


### 2026-10-26 新增批次中的 L3 重点论文

| Paper | Venue | Topic |
|-------|-------|-------|
| HF-Transformer | INFOCOM 2026 | 非预训练包头字段加密流量分类 |
| PP-OpenNet | INFOCOM 2026 | 隐私保护开放集流量分类 |
| GenETC | TDSC 2026 | 动态图增强预训练流量分类 |

## 重点学术报告 · 2026-11-17

[2026-COSINT-北邮时金桥](./03-paper-notes/2026-COSINT-北邮时金桥.md) 已整理 DHOR 低基率识别与 DHBCorr 大规模流关联，保留本地 PDF 及 54 页提要、页图和文本层。标识为 `academic-talk`、L3、高度相关、`report-only`。

2026-11-18 新入库的 13 篇论文均完成 L3 深读，联动更新见[阅读队列](./00-dashboard/reading-queue.md)和[证据索引](./09-claims/claims-index.md)。
