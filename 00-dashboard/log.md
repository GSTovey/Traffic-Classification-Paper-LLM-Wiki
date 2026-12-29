## [2026-11-03] deep-analysis | 2024–2026 四大安全顶会对口论文
- Changed:
  - 28 篇标准论文（2024 年 8 篇、2025 年 12 篇、2026 年 8 篇）统一为 `status: deep-analyzed`、`reading_level: L3`。
  - 每篇笔记追加证据边界与知识层同步说明，保留现有方法、实验、局限和证据章节。
- Updated:
  - 网站指纹、加密流量、恶意流量、流量表征综述页。
  - `08-comparisons/method-comparison-table.md` 批次矩阵。
  - `09-claims/claims-index.md` 待审核证据入口。
  - `12-research-fronts/index.md`、Dashboard、README、AGENTS 和阅读队列。
- Added:
  - `10-outputs/reports/2026-11-03-four-top-security-venues-depth-analysis-coverage.md`
- Notes:
  - 按 frontmatter 的年份和 venue 判定；排除 AsiaCCS、NSDI、年份与文件名不一致的 2022 OpenVPN，以及 `kb_read_only: true` 隔离笔记。
  - 未删除或覆盖原始 PDF/MinerU；未执行 git commit/push。

# Knowledge Base Log

本文件用于记录 Traffic_Papers 知识库的维护历史。
原则上只追加，不删除历史记录。

## [2026-10-23] capability-audit | Cross-paper innovation workflow and Tor-over-Proxy pilot

- Added:
  - `00-dashboard/research-capability-pilot.json`
  - `00-dashboard/research-capability-audit.md`
  - `00-dashboard/research-review-queue.md`
  - `09-claims/evidence-ledger.schema.json`
  - `09-claims/evidence-ledger.jsonl`
  - `12-research-fronts/tor-over-proxy-low-fpr-detection.md`
  - `templates/claudian-prompts/09-research-problem-analysis.md`
  - `scripts/research_capability_audit.py`
- Updated:
  - `12-research-fronts/research-front-template.md`
  - `templates/method-note-template.md`
  - `05-methods/factorized-detection.md`
  - `11-my-papers/my-research-thread.md`
  - `templates/claudian-prompts/02-update-knowledge-base.md`
  - `templates/claudian-prompts/05-quality-check.md`
  - `templates/claudian-prompts/06-ingest-pipeline.md`
  - `AGENTS.md`
  - `README.md`
  - `README.zh-CN.md`
  - `00-dashboard/index.md`
  - `12-research-fronts/index.md`
  - `03-paper-notes/2025-NDSS-The_Discriminative_Power_of_Cross-layer_RTTs_in_Fingerprinting_Proxy_Traffic.md`
- Notes:
  - 保留 11 篇论文试点，不批量重写历史笔记。
  - Tor-over-Proxy 试点审计结果：0 个阻断性错误、0 个重要质量问题、1 个非阻断性历史建议。
  - 证据账本仅登记 NestTor 的 4 条关键主张；未经审核的证据不会自动更新共识。
  - 未执行实验重跑、文件删除、Git commit 或 push。

---

## [2026-05-27] init | Create Traffic_Papers framework

- Created Obsidian vault framework for paper knowledge management.
- Created directories for PDF files, MinerU Markdown files, paper notes, concepts, methods, tasks, surveys, comparisons, claims, and outputs.
- Created templates for paper notes and knowledge pages.
- Created Claudian prompt templates for paper ingestion, knowledge base update, deep method analysis, reproduction analysis, and quality check.
- Created AGENTS.md to define the knowledge base maintenance rules.

Next steps:

- Import PDF files into `00-inbox/PDFs/`.
- Use MinerU to convert PDFs into Markdown and place them in `02-parsed-markdown/`.
- Use Claudian to generate structured paper notes in `03-paper-notes/`.

---

## [2026-05-27] parse | MinerU Batch PDF Parsing

- Added:
  - 50 篇 PDF 通过 MinerU API 批量解析为 Markdown
  - 输出位于 `02-parsed-markdown/`，原始结果位于 `01-mineru-output/`
- Notes:
  - 使用 `scripts/mineru_batch_parse.py`，vlm 模型，5 批次，全部成功

---

## [2026-05-27] ingest | Batch Paper Note Generation

- Added:
  - 50 篇结构化中文论文笔记，位于 `03-paper-notes/`
- Notes:
  - 每篇笔记包含 YAML frontmatter + 0-12 章节
  - 使用中文撰写，保留英文专业术语

---

## [2026-05-27] refactor | Directory Cleanup and Naming Unification

- Changed:
  - `00_Inbox` → `00-inbox`
  - `01_MinerU_Output` → `01-mineru-output`
  - `02_Parsed_Markdown` → `02-parsed-markdown`
  - `99_Logs` → `99-logs`
- Removed:
  - `01-pdf/`（空目录，与 `00-inbox/PDFs` 重复）
  - `02-mineru-md/`（空目录，与 `02-parsed-markdown` 重复）
  - `03_Paper_Notes/`（空目录，与 `03-paper-notes` 重复）
  - `04_Cards/`（空目录）
- Notes:
  - 统一使用连字符命名风格
  - 更新了 AGENTS.md、dashboard、脚本中的路径引用

---

## [2026-05-27] supplement | Dashboard Update & Knowledge Pages Supplement

- Updated:
  - `00-dashboard/index.md` — 更新页面计数、链接验证
  - `00-dashboard/reading-queue.md` — 50 篇论文状态标记
  - `00-dashboard/open-questions.md` — 16 条开放研究问题
  - `00-dashboard/research-map.md` — 链接指向实际存在的页面
- Added:
  - 5 个任务页：encrypted-traffic-detection, app-fingerprinting, anomaly-detection, tunnel-detection, traffic-representation
  - 4 个综述页：survey-traffic-foundation-model, survey-website-fingerprinting, survey-malicious-traffic-detection, survey-few-shot-learning
  - `00-dashboard/quality-check-report.md`
- Notes:
  - 知识层总计：9 概念 + 8 方法 + 8 任务 + 5 综述 + 2 对比 + 2 Claims = 34 个页面

---

## [2026-05-27] cleanup | Broken Wikilinks Cleanup & LLM/Multi-agent Content Removal

- Removed:
  - `04-concepts/llm-for-cybersecurity.md` — 用户研究方向暂不涉及 LLM/多智能体
- Updated:
  - `00-dashboard/index.md` — 同步最新数字，移除 LLM/multi-agent 引用，补充任务页和综述页列表
  - `00-dashboard/research-map.md` — 移除 LLM/multi-agent 条目，添加新任务页和综述页
  - `00-dashboard/open-questions.md` — 修复 llm-for-cybersecurity 断链
  - `AGENTS.md` — 更新研究方向列表，移除 LLM/multi-agent 方向
  - 9 个概念页（04-concepts/）— 清除断链，转换为纯文本
  - 8 个方法页（05-methods/）— state-space-model.md 修复 6 个断链
  - 8 个任务页（06-tasks/）— 清除断链
  - 5 个综述页（07-surveys/）— 清除断链
  - ~50 篇论文笔记（03-paper-notes/）— 清除断链
- Notes:
  - 概念页中大量使用人类可读名称（如 `Contrastive Learning`）而非 kebab-case（`contrastive-learning`），全部转为纯文本
  - 论文笔记中 paper title 级别的 wikilinks 全部转为纯文本
  - 修复总计约 200+ 条断链

---

## [2026-05-27] deep-analysis | 14 篇重点论文深度分析

- Updated:
  - 14 篇 CCF B+ 论文笔记完成深度分析，涵盖 6 个研究主题
- Papers analyzed (by topic):
  - **加密流量预训练/基础模型**：SoK (S&P 2025), Sweet Danger (SIGCOMM 2025), MM4flow (CCS 2025), ET-BERT (WWW 2022)
  - **恶意加密流量检测**：1‰ Samples (CCS 2025), SmartDetector (TIFS 2025)
  - **网站指纹攻击与防御**：Swallow (CCS 2025), USENIX 2023 RF, USENIX 2024 Proxy, S&P 2024 Palette
  - **匿名/应用流量分类**：AN-Net (WWW 2024), Flowprint (NDSS 2020)
  - **少样本/开放集学习**：Open-Set Semi-Supervised (TIFS 2026), YaTC (AAAI 2023)
- Enhancement summary:
  - 总计 14 篇笔记从 ~400 行扩展至 600-760 行
  - 新增 ~200 条证据记录
  - 每篇论文新增方法公式推导、消融实验分析、跨论文关联
  - 重点增强 Sections 3-7 和 10
- Notes:
  - 3 批并行处理（5+5+4 agents），总耗时约 20 分钟
  - 跨论文关联：ET-BERT - YaTC - MM4flow - Sweet Danger - SoK 形成完整方法演进链
  - SmartDetector - 1‰ Samples 形成恶意检测方法对比
  - Swallow - USENIX 2023 - S&P 2024 形成 WF 攻防三角

---

## [2026-05-27] supplement | Project Overview Document Creation

- Added:
  - `00-dashboard/project-overview.md` — 项目全景速览文档（302 行）
- Updated:
  - `00-dashboard/index.md` — 核心入口表增加 project-overview 和 quality-check-report 链接
- Notes:
  - 文档定位：任何智能体首次接触知识库时的 2 分钟对齐入口
  - 涵盖 16 个章节：定位、架构、目录速查、研究方向、深度论文、Claims、矛盾、质量问题、入库流程、笔记结构、命名规范、写作规则、场景导航、工具链、时间线、智能体说明
  - 包含 6 个场景导航（综述写作、方法对比、论文复现、Research Gap、新论文入库、质量检查）

---

## [2026-05-29] supplement | 开源注册表创建与全局更新

- Added:
  - `08-comparisons/open-source-registry.md` — 开源模型/方法注册表
    - 21 个已确认开源的方法/模型（含仓库地址、功能、用法、语言）
    - 3 个计划开源/待确认的方法
    - 20+ 个高频对比基线但暂未找到开源地址的方法（按领域分类）
    - 6 个 CLET 论文确认有公开实现但缺具体地址的方法
    - 16 个第三方参考工具（流量分析、混淆代理、基础设施）
- Updated:
  - `08-comparisons/method-comparison-table.md` — 新增"开源"和"代码地址"两列，18 个方法全部标注开源状态
  - `00-dashboard/index.md` — 综述页与对比表节新增 open-source-registry 链接，对比表数量 2→3
- Notes:
  - 知识库对比页从 2 个增至 3 个（method-comparison-table, dataset-comparison-table, open-source-registry）
  - 高频基线追踪：AppScanner (10+ 篇)、TSCRNN (7+ 篇)、FlowPic (5+ 篇)、CUMUL (5+ 篇) 为最常被对比但无开源地址的方法
  - 所有信息来源于 50 篇论文笔记的 frontmatter `code` 字段和 Section 7.1 内容

---

## [2026-05-29] supplement | 入库去重机制与一键管道

- Added:
  - `00-dashboard/paper-registry.md` — 论文去重注册表（50 篇论文的 DOI/标题/作者/年份/venue 索引）
  - `templates/claudian-prompts/00-check-duplicate.md` — 去重检查提示词（三轮匹配：DOI 精确、标题关键词、作者+年份+venue 交叉）
  - `templates/claudian-prompts/06-ingest-pipeline.md` — 一键入库管道（去重 → 解析 → 笔记 → 知识层全量更新 → 全局索引）
- Updated:
  - `AGENTS.md` — §5 入库流程新增步骤 0 去重检查 + §5.2 一键入库流程
  - `00-dashboard/project-overview.md` — §9 入库流程从 15 步扩展为 17 步（含去重和注册表更新）、场景 E 更新为一键流程
  - `00-dashboard/index.md` — 核心入口表新增 paper-registry 链接
- Notes:
  - 去重策略：用户选择"询问后决定"模式，疑似重复时暂停列出候选
  - 一键管道覆盖：去重 → MinerU 解析 → 笔记生成 → 概念/方法/任务/综述/对比表/开源注册表/Claims 更新 → paper-registry/reading-queue/index/log 更新
  - 注册表字段：doi, title_key（归一化标题）, year, venue, first_author, filename, note

---

## [2026-05-29] quality-check | 知识库质量复查与报告更新

- Updated:
  - `00-dashboard/quality-check-report.md` — 全面重写，更新为 2026-05-29 状态
  - `00-dashboard/project-overview.md` — 修复格式错误链接 `AGENTS.md` → `AGENTS.md`
- Notes:
  - 复查结果：断链从 ~300 条降至 27 条（仅 dashboard 待创建页面），实验章节 2 篇已修复
  - 未修复：12 篇旧格式 frontmatter、12 篇缺失 mineru_md、3 篇缺失 pdf、1 篇 pdf 指向错误
  - 新发现：project-overview.md 中 `AGENTS.md` 格式错误，已修复
  - 剩余断链全部位于 dashboard 待扩展页面章节，指向 13 个尚未创建的概念/方法页面

---

## [2026-05-29] fix | 12 篇论文 Frontmatter 统一修复

- Updated:
  - 12 篇论文笔记的 YAML frontmatter 全部重构为标准格式
  - `00-dashboard/quality-check-report.md` — 更新状态：frontmatter/pdf/mineru_md 全部标记为已修复
- Fixed papers:
  - `2018-CS-An_Efficient_Feature_Generation...md`
  - `2018-Trans_IFS-Robust_Smartphone_App...md`
  - `2019-INFOCOM-FS-Net...md`
  - `2022-HPCC-MTBD_HTTPS_Tunnel...md`
  - `2022-ICMLA-Separating_Flows...md`
  - `2022-TBD-Identification_of_Encrypted...md`
  - `2022-WWW-ET-BERT...md`
  - `2023-AAAI-Yet_Another_Traffic_Classifier...md`
  - `2023-ComputerNetworks-Few-shot_encrypted...md`
  - `2023-SIGKDD-A_lightweight__efficient...md`
  - `2023-USENIX-Subverting_Website...md`
  - `2024-INFOCOM-Causality_Correlation...md`
- Notes:
  - 修复内容：title→title_original+title_cn, 新增 mineru_md (12篇)、pdf (3篇)、修正 pdf 指向 (3篇 .md→.pdf)
  - 移除非标准字段：keywords, date_added, date_created, related_papers, affiliations, topic, project, arxiv
  - 新增标准字段：research_area, task, method, dataset, code, relevance
  - 修复后：50/50 篇标准格式 frontmatter，50/50 篇有 pdf 路径，50/50 篇有 mineru_md 路径

---

## [2026-05-29] ingest | 批量入库 29 篇新论文

- Added:
  - 29 篇新论文笔记（`03-paper-notes/`），知识库总量从 50 篇增至 79 篇
  - 29 篇 PDF 导入 `00-inbox/PDFs/`
  - 30 份 MinerU Markdown 生成至 `02-parsed-markdown/`（含 1 篇已存在）
- Updated:
  - `00-dashboard/paper-registry.md` — 新增 29 条注册记录（#51–#79），统计更新至 79 篇
  - `00-dashboard/reading-queue.md` — 新增 17 条阅读队列条目（12 篇已在队列中）
  - `00-dashboard/index.md` — 论文数量 50→79，PDF/MinerU/笔记/对比表计数同步更新
- New papers by venue:
  - **顶级会议**：S&P (TrafficFormer), CCS (MetaTraffic), KDD (Wedjat, Traffic-Explainer), NeurIPS (FlowRefiner), NDSS (Black-Box Evasion), USENIX Security (CertTA)
  - **知名期刊**：TDSC (DAIR-FedMoE), TON (P2P Detection), JCN (6 篇), TNSM, TSC, CCPE
  - **其他**：ICASSP, arXiv (Bias, Nethira, TrafficMoE)
- Research topics:
  - 流量分类：19 篇（预训练模型、MoE、联邦学习、噪声鲁棒、可视化、多模态）
  - 恶意流量检测：6 篇（逃逸攻击、P2P 攻击、动态分类、数据稀缺）
  - 对抗鲁棒性：2 篇（CertTA、Black-Box Evasion）
  - 可解释性：1 篇（Traffic-Explainer）
  - 偏差分析：1 篇（Bias in the Shadows）
- Notes:
  - 来源：`/Users/tovey/Downloads/Papers2read/`（37 篇 PDF）
  - 去重：3 篇与已有论文重复，已跳过
  - MinerU 解析：30 篇新解析（1 篇已有解析）
  - 笔记级别：L2（标准阅读）
  - 处理方式：4 批并行 Agent 生成笔记

---

## [2026-06-01] refactor | 研究动机链与叙事分析结构迭代

- Updated:
  - `templates/paper-note-template.md` — 新增 §3.4 问题发现路径、§3.5 科学假设形成、§13 写作叙事与故事线分析
  - `templates/claudian-prompts/01-ingest-paper.md` — 深度分析论文（CCF A/B 或 L3+）必须补充 §3.4/§3.5/§13
  - `templates/claudian-prompts/02-update-knowledge-base.md` — 新增动机模式和叙事模式对比表输出要求
  - `templates/claudian-prompts/05-quality-check.md` — 新增 5 项检查（问题发现路径、科学假设、叙事分析、对比表时效性）
  - `00-dashboard/index.md` — 对比表数量 3→5，新增 motivation-pattern-comparison 和 narrative-pattern-comparison 链接
- Added:
  - `templates/claudian-prompts/07-motivation-narrative-analysis.md` — 研究动机链与全文叙事分析专用提示词
  - `08-comparisons/motivation-pattern-comparison.md` — 研究动机模式横向对比表
  - `08-comparisons/narrative-pattern-comparison.md` — 叙事模式横向对比表
- Notes:
  - 最小结构迭代：不删除任何文件，不批量重写已有笔记
  - 试运行论文：Flowprint、Deep Fingerprinting、ET-BERT（3 篇代表性论文）

---

## [2026-06-03] quality-fix | 全库质量检查与补全

- Fixed:
  - H1: COMST frontmatter doi 缺少闭合引号 → 已修复
  - H2: Plug-in 论文 pdf 字段 .md → .pdf → 已修复
  - H3: TNSM/AIA/ICAACE 三篇 pdf: unknown → 已补充实际 PDF 路径
  - H4: 12 篇论文缺失 reading-queue 条目 → 已补充
  - H5: JKing/JKSU 重复文件清理 → 删除 JKing 重复 PDF/MinerU MD，创建 JKSU 标准命名笔记
  - M1: 48 条断链 wikilinks → 已在 13 篇论文笔记中转为纯文本
  - M6: EITCE code: null → code: unknown
- Updated:
  - `00-dashboard/paper-registry.md` — JKing → JKSU 条目修正
  - `00-dashboard/reading-queue.md` — 新增 12 条阅读记录 + JKing→JKSU 引用修正
  - `AGENTS.md` — §2.3 补充 5 个对比表列表，§9 新增 prompt 07 入口
  - `README.md` — 对比表数量 3→5
  - `README.zh-CN.md` — 对比表数量 3→5
- Notes:
  - 全库 79 篇论文审计完成，所有 HIGH/MEDIUM 优先级问题已修复
  - 12 篇新增 reading-queue 论文：2017-TIFS, 2020-TIFS, 2022-USENIX, 2023-CCS(Point), 2023-NDSS, 2023-S&P, 2023-TNET, 2024-CCS×3, 2024-NDSS, 2024-TNET
  - JKing 是 JKSU (Journal of King Saud University) 的错误缩写，已统一为 JKSU

---

## [2026-06-09] ingest | 批量入库 13 篇新论文

- Added:
  - 13 篇新论文笔记（`03-paper-notes/`），知识库总量从 79 篇增至 92 篇
  - 13 篇 PDF 导入 `00-inbox/PDFs/`
  - 13 份 MinerU Markdown 生成至 `02-parsed-markdown/`
- Updated:
  - `00-dashboard/paper-registry.md` — 新增 13 条注册记录（#80–#92），统计更新至 92 篇
  - `00-dashboard/reading-queue.md` — 新增 13 条阅读队列条目
  - `00-dashboard/index.md` — 论文数量 79→92，PDF/MinerU/笔记/对比表计数同步更新
  - `README.md` — 论文数量 79→92
  - `README.zh-CN.md` — 论文数量 79→92
- New papers by venue:
  - **顶级会议**：NDSS (Flow Correlation, MirageFlow, Tor Bridge), USENIX Security (OpenVPN), AAAI (MIETT), INFOCOM (FlowPic)
  - **知名期刊**：TIFS (Exploring Uncharted Waters, ASNet), JIoT (Malware Detection), JPDC (Multi-ARCL), IWQoS (TraGe)
  - **其他**：arXiv (NetMamba, TrafficGPT)
- Research topics:
  - 流量分类：7 篇（FlowPic, NetMamba, TrafficGPT, MIETT, TraGe, Multi-ARCL, ASNet）
  - 网站指纹：1 篇（Exploring Uncharted Waters）
  - Tor 匿名性/攻击：3 篇（Flow Correlation, MirageFlow, Tor Bridge）
  - VPN 指纹：1 篇（OpenVPN）
  - 恶意流量检测：1 篇（Malware Detection）
- Notes:
  - 来源：`/Users/tovey/Downloads/papers_temp/`（13 篇 PDF）
  - 去重检查：NetMamba (2024-arXiv) 与已有 NetMamba+ (2026-arXiv) 疑似相关但用户确认两篇都保留
  - MinerU 解析：13 篇全部成功（vlm 模型，1 批次）
  - 笔记级别：L2（标准阅读）
  - 处理方式：3 批并行 Agent 生成笔记

---

## [2026-06-09] knowledge-update | 13 篇新论文知识层全量更新

- Updated:
  - `04-concepts/` — 7 个概念页更新（traffic-classification, encrypted-traffic-analysis, traffic-representation-learning, traffic-foundation-model, website-fingerprinting, malicious-traffic-detection, tunnel-detection）
  - `05-methods/` — 7 个方法页更新（transformer, state-space-model, graph-neural-network, pre-training-finetuning, convolutional-network, self-supervised-learning, multi-modal-fusion）
  - `06-tasks/` — 6 个任务页更新（traffic-classification, website-fingerprinting, encrypted-traffic-detection, tunnel-detection, malicious-traffic-detection, traffic-representation）
  - `07-surveys/` — 4 个综述页更新（survey-encrypted-traffic-analysis, survey-traffic-foundation-model, survey-website-fingerprinting, survey-malicious-traffic-detection）
  - `08-comparisons/` — 5 个对比表全部更新
    - `method-comparison-table.md` — 新增 13 个方法条目
    - `dataset-comparison-table.md` — 新增 14 个数据集条目
    - `open-source-registry.md` — 新增 4 个已确认开源方法（SUMo, NetMamba, Multi-ARCL, ASNet），确认开源总数从 26 增至 30
    - `motivation-pattern-comparison.md` — 新增 6 个论文的动机模式分析
    - `narrative-pattern-comparison.md` — 新增 3 个论文的叙事模式分析
  - `09-claims/` — 2 个 Claims 页面更新
    - `claims-index.md` — 新增 7 条核心观点（#36–#42）
    - `contradictions.md` — 新增 1 组矛盾（预训练是否必要：ASNet vs ET-BERT/YaTC/MM4flow）
- Notes:
  - 31/37 个知识层页面完成更新，6 个无需更新（anomaly-detection×2, few-shot-traffic-learning, contrastive-learning, app-fingerprinting, survey-few-shot-learning）
  - 6 批并行 Agent 处理，总耗时约 9 分钟
  - 核心发现：ASNet 无预训练 SOTA 引发"预训练是否必要"新矛盾，已记录至 contradictions.md
  - 开源方法新增：SUMo (flow correlation), NetMamba (SSM), Multi-ARCL (continual learning), ASNet (no-pretraining)

---

## [2026-06-09] deep-analysis | 26 篇 CCF A 级论文深度分析

- Updated:
  - 26 篇 CCF A 级论文笔记完成深度分析，知识库深度分析总量从 14 篇增至 40 篇
- Papers analyzed (by venue):
  - **CCS**：Deep Fingerprinting (2018), Whisper (2021), Point Cloud Malicious Detection (2023), MetaTraffic/Tunneled Flooding (2024), Training Robust Classifiers (2025)
  - **S&P**：Robust Multi-tab WF (2023), Palette WF Defense (2024), TrafficFormer (2025)
  - **NDSS**：Unknown Encrypted Malicious Traffic (2023), Fine-grained Webpage Fingerprinting (2024), Low-quality Training Data Detection (2024), Black-Box Evasion Attack (2026)
  - **USENIX Security**：CertTA Certified Robustness (2025)
  - **SIGCOMM**：（无新增，此前已完成）
  - **INFOCOM**：FlowPic (2019)
  - **AAAI**：MIETT Multi-Instance Transformer (2025)
  - **NeurIPS**：FlowRefiner Label Noise (2025)
  - **KDD**：Wedjat Causal Evasion (2025), Traffic-Explainer (2026)
  - **WWW**：DecETT App Fingerprinting (2025)
  - **TIFS**：DApp GNN (2021), FG-SAT (2025), ASNet (2025), FEC-OSL (2026), MT-DEGCL (2026)
  - **SIGKDD**：LEXNet Explainable CNN (2023)
- Enhancement summary:
  - 总计 26 篇笔记从 ~400 行扩展至 400-800 行
  - 新增 ~300+ 条证据记录
  - 每篇论文新增：§3.4 问题发现路径、§3.5 科学假设形成、§4 公式推导、§6 消融实验分析、§13 写作叙事与故事线分析（5 小节）、§14 跨论文关联
- Notes:
  - 6 批并行 Agent 处理（4+4+4+4+4+6），总耗时约 25 分钟
  - 跨论文关联：DF → Palette → Swallow 形成 WF 攻防演进链；ET-BERT → TrafficFormer → MIETT 形成预训练方法演进链
  - 重点方法对比：FlowPic vs ET-BERT vs ASNet（表征学习 vs 无需预训练）、CertTA vs SmartDetector（认证鲁棒性 vs 对比学习鲁棒性）
  - 知识库总深度分析论文数：40 篇（14 篇此前 + 26 篇本次）

---

## [2026-06-09] fix | 全库断链修复（267 → 0）

- Fixed:
  - 213 条概念名 wikilinks 转为纯文本（13 篇论文笔记中的 ET-BERT、YaTC、加密流量分类 等）
  - 15 条跨论文引用文件名修正（CertTA、Low-quality training data、MirageFlow、Wedjat、ET-BERT venue typo、Holmes WF 等，8 个文件）
  - 98 条知识层路径限定 wikilinks 去除路径前缀和 `.md` 后缀（路径前缀去除 + 后缀去除，13 个知识层页面）
  - 13 个 dashboard 待扩展页面 wikilinks 转为纯文本（index.md + research-map.md）
  - 5 个 dashboard AGENTS.md 引用修复（log.md + quality-check-report.md + project-overview.md）
- Updated:
  - `00-dashboard/project-overview.md` — 质量问题表更新：断链 ~300→0
- Notes:
  - 断链分三类：① 概念名 stubs（213 条，批量 Python 脚本转纯文本）② 跨论文引用文件名不匹配（15 条，Agent 逐一修正）③ 路径限定+.md 后缀链接（98 条，批量去除前缀和后缀）
  - 全库验证通过：03-paper-notes/（92 篇）、04-concepts/（9 个）、05-methods/（8 个）、06-tasks/（8 个）、07-surveys/（5 个）、08-comparisons/（5 个）、09-claims/（2 个）、00-dashboard/ — 全部 wikilinks 指向有效目标
  - 3 批并行处理（Python 批量脚本 + 2 个 Agent），总耗时约 5 分钟

---

## [2026-06-09] fix | 全库质量验证与补全

- Fixed:
  - 34 篇论文 frontmatter 补充 research_area/task/method 字段（25 篇转换为 inline 数组格式，9 篇已有 multi-line 格式）
  - `00-dashboard/index.md` — Claims 计数修正 42→27
  - `00-dashboard/project-overview.md` — Claims 计数修正 42→27
  - `00-dashboard/log.md` — 5 条 wikilinks 转为纯文本（ET-BERT、YaTC、加密流量分类等）
  - `00-dashboard/quality-check-report.md` — 全面更新至 2026-06-09 状态
- Verified:
  - reading-queue.md：101 行 = 9 important + 92 processed（9 篇核心论文在两个 section 中各出现一次，设计如此）
  - open-source-registry.md：30 个已确认开源方法，数量正确
  - 全库 92 篇论文均有 research_area/task/method 字段（100%）
- Updated:
  - `00-dashboard/quality-check-report.md` — 统计数据更新至 92 篇 / 40 篇深度 / 30 开源 / 0 断链

---

## [2026-06-10] deep-analysis | 6 篇 arXiv 论文深度分析

- Updated:
  - 6 篇 arXiv 论文笔记完成 L3 深度分析，知识库深度分析总量从 40 篇增至 46 篇
- Papers analyzed:
  - **NetMamba+ (2026-arXiv)**: Mamba+Flash Attention+多模态+OOD+LDA，786 行
  - **TrafficMoE (2026-arXiv)**: 稀疏 MoE+不确定性过滤+条件聚合，555 行
  - **STAR (2025-arXiv)**: 零样本 HTTPS 网站指纹+跨模态对比学习，663 行
  - **Bias in the Shadows (2026-arXiv)**: 捷径学习检测+AMI+特征遮蔽，596 行
  - **TrafficGPT (2024-arXiv)**: GPT-style 自回归+线性注意力+流量生成（升级已有 §13），733 行
  - **NetMamba (2024-arXiv)**: 单向 Mamba+MAE 预训练（升级已有 §13），731 行
- Enhancement summary:
  - 6 篇笔记总计从 ~1800 行扩展至 ~4000 行
  - 每篇新增：§3.4 问题发现路径、§3.5 科学假设形成、§4.4 公式推导、§6 消融实验分析、§13 写作叙事分析、§14 跨论文关联
  - 新增 ~100+ 条证据记录
- Updated knowledge layer:
  - `04-concepts/` — 7 个概念页更新（traffic-foundation-model, encrypted-traffic-analysis, traffic-classification, traffic-representation-learning, website-fingerprinting, malicious-traffic-detection, tunnel-detection）
  - `05-methods/` — 6 个方法页更新（state-space-model, transformer, contrastive-learning, pre-training-finetuning, multi-modal-fusion, self-supervised-learning）
  - `06-tasks/` — 3 个任务页更新（traffic-classification, website-fingerprinting, malicious-traffic-detection）
  - `07-surveys/` — 3 个综述页更新（survey-encrypted-traffic-analysis, survey-traffic-foundation-model, survey-website-fingerprinting）
  - `08-comparisons/` — 5 个对比表更新
  - `09-claims/` — 新增 6 条 Claims（#28–#33）+ 4 组新矛盾
- Updated dashboard:
  - `00-dashboard/index.md` — 深度分析 40→46，Claims 27→33，矛盾 9→13
  - `00-dashboard/project-overview.md` — 新增第三批深度分析列表、跨论文关联链新增 4 条
  - `00-dashboard/reading-queue.md` — 6 篇论文状态 processed → deep-analyzed
  - `00-dashboard/quality-check-report.md` — 统计更新
- Notes:
  - 2 批并行处理（6 篇深度分析 + 5 篇知识层更新），总耗时约 15 分钟
  - 新增跨论文关联链：SSM 演进线、MoE 架构线、评估批判三角、流量生成线
  - 关键发现：TrafficMoE 去预训练 F1 下降 24.4%，进一步支持预训练必要性

---

## [2026-06-11] structure | 新增个人论文隔离区 `11-my-papers/`

- Added:
  - `11-my-papers/notes/` — 个人论文笔记目录
  - `11-my-papers/my-research-thread.md` — 研究轨迹总览页
  - `11-my-papers/my-paper-registry.md` — 个人论文注册表
  - `templates/my-paper-note-template.md` — 个人论文笔记模板（轻量 + 深度分析双模式）
  - `templates/claudian-prompts/08-ingest-my-paper.md` — 个人论文入库管道（含晋升机制）
- Updated:
  - `AGENTS.md` — 新增 §2.4 个人论文区、§3.5 命名规范、§5.2 入库流程、§7 链接规则第 7 条、§8 禁止事项第 11-12 条、§9 推荐处理顺序
  - `README.md` — 目录结构、Highlights、Workflow 新增个人论文说明
  - `00-dashboard/index.md` — 知识区表格新增 `11-my-papers/` 条目
- Notes:
  - 设计原则：受控渗透隔离 — 个人论文可只读链接到主知识库，主知识库永不自动引用个人论文
  - 晋升机制：已发表/已认可 + confidence ≥ medium + 用户主动要求 → 在 03-paper-notes/ 创建标准笔记 + 完整知识层更新，个人笔记保留并标注 promoted_to
  - 个人论文不计入主知识库统计（92 篇不变）

---

## [2026-06-11] [research-material] ingest | JA4T-RAC + JA4Tor + ContinualTor（历史操作记录；JA4Tor 项已于 2026-10-21 撤销）

- Added:
  - [[2025-TIFS-JA4T-RAC]] — JA4T 指纹 + 检索增强分类，IEEE TIFS 2025
  - `2026-USENIXSec-JA4Tor` — 已于 2026-10-21 撤销的旧记录；该条的 venue、方法与数值不作为知识证据，现行记录见 [[03-paper-notes/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions|NestTor (TNSM 2026)]]。
  - [[2026-arXiv-ContinualTor]] — 持续学习暗网检测，在审
- Updated:
  - [[my-paper-registry]] — 新增 3 行（2026-06-17 更正为 1 篇个人研究 + 2 篇背景引用）
  - [[my-research-thread]] — 更新时间线、主题图、方法演进、开放问题、统计
  - `00-dashboard/index.md` — 11-my-papers 计数 0→3
- Notes:
  - 角色口径已于 2026-06-17 更正：只有 JA4Tor 计入个人研究主线；JA4T-RAC 和 ContinualTor 仅作为背景引用和技术上下文
  - 三篇材料共享 JA4/JA4+/E-JA4 指纹技术基础，但不共同构成个人研究主线
  - 2 篇已发表（TIFS + USENIX Sec），1 篇在审
  - Confidence: high（全部三篇）
  - 主知识库未更新（隔离规则）

---

## [2026-06-15] ingest | High-Precision and Efficient Anonymous Traffic Classification in the Real-World Network Environment

- Added:
  - [[2025-TON-High_Precision_and_Efficient_Anonymous_Traffic_Classification_in_the_Real-World]]
  - [[04-concepts/anonymous-traffic-identification]]（新概念页面）
- Updated:
  - [[06-tasks/traffic-classification]]
  - [[08-comparisons/method-comparison-table]]
  - [[00-dashboard/paper-registry]]
  - [[00-dashboard/reading-queue]]
- Notes:
  - TON 2025，CCF-A 级期刊
  - 提出 SequOcc 预处理方法（Stream Merging + Pixelization），预处理速度提升 54.55%
  - 首个真实骨干网匿名流量数据集
  - 标记为 L3 核心论文

---

## [2026-06-15] ingest | Learning Flow Semantics via Contrastive Pre-training for Encrypted Traffic Analysis

- Added:
  - [[2026-TDSC-Learning_Flow_Semantics_for_Encrypted_Traffic_Analysis_A_Contrastive_Pre-training_Approach]]
- Updated:
  - [[05-methods/contrastive-learning]]
  - [[06-tasks/traffic-classification]]
  - [[08-comparisons/method-comparison-table]]
  - [[00-dashboard/paper-registry]]
  - [[00-dashboard/reading-queue]]
- Notes:
  - TDSC 2026，CCF-A 级期刊
  - 提出包级+流级双层对比预训练框架，全面超越 ET-BERT 等方法，性能提升 >50%
  - 四种流量特定数据增强策略（包重排、包丢失、包分割、时间抖动）
  - 后训练策略解决预训练-微调兼容性问题
  - 标记为 L3 核心论文

---

## [2026-06-16] review | Tor-over-Proxy-Tunnel research directions v4

- Added:
  - [[10-outputs/reports/Tor-over-Proxy-Tunnel-研究问题挖掘-v4-深度审阅]]
- Updated:
  - [[00-dashboard/log]]
- Notes:
  - 使用 academic-research-suite-traffic 与 idea-evaluator 对 v3 前三个研究方向进行多角色深度审阅。
  - 新增通俗解释、审稿人质疑、多轮回应、实验协议、novelty 重塑和 integrity gate。
  - 未更新主知识沉淀层，遵守个人论文区隔离规则。

---

## [2026-06-16] plan | Tor-over-Proxy-Tunnel direction proposals

- Added:
  - [[10-outputs/reports/Tor-over-Proxy-Tunnel-方向1-协议指纹鲁棒性研究方案]]
  - [[10-outputs/reports/Tor-over-Proxy-Tunnel-方向2-活动语义泄漏研究方案]]
  - [[10-outputs/reports/Tor-over-Proxy-Tunnel-方向3-网站指纹泄漏研究方案]]
- Updated:
  - [[00-dashboard/log]]
- Notes:
  - 分别为三个研究方向新增独立研究方案文档。
  - 每份文档包含研究问题、研究价值、科学假设、验证方法、主实验流程、模型模块和对比基线。

---

## [2026-06-16] revise | Tor-over-Proxy-Tunnel comparison baselines

- Updated:
  - [[10-outputs/reports/Tor-over-Proxy-Tunnel-方向1-协议指纹鲁棒性研究方案]]
  - [[10-outputs/reports/Tor-over-Proxy-Tunnel-方向2-活动语义泄漏研究方案]]
  - [[10-outputs/reports/Tor-over-Proxy-Tunnel-方向3-网站指纹泄漏研究方案]]
  - [[00-dashboard/log]]
- Notes:
  - 将对比方法从简单架构列表改为带标注的论文级对比表。
  - 区分近期论文级、适配论文级、经典任务基线、通用架构基线和本文消融。

---

## [2026-06-17] analysis | Tor-over-Proxy-Tunnel direction 1 fingerprint robustness

- Added:
  - [[10-outputs/reports/Tor-over-Proxy-Tunnel-方向1-协议指纹鲁棒性深度分析]]
- Updated:
  - [[00-dashboard/log]]
- Notes:
  - 单独分析方向 1 的研究定位、baseline 选择、SOTA 对比方法和开源状态。
  - 明确该方向更偏网络指纹攻防/检测可靠性审计，而非普通流量多分类。
  - 补充从 pcap 输入到功能保持攻击、防御和部署评估的完整 pipeline。

---

## [2026-06-17] maintenance | JA4Tor personal-research role correction

- Updated:
  - [[11-my-papers/my-research-thread]]
  - [[11-my-papers/my-paper-registry]]
  - `2026-USENIXSec-JA4Tor`（旧记录已于 2026-10-21 由 NestTor 终版替换，不再作为有效笔记链接）
  - [[2025-TIFS-JA4T-RAC]]
  - [[2026-arXiv-ContinualTor]]
  - [[00-dashboard/index]]
  - [[10-outputs/reports/Tor-over-Proxy-Tunnel-研究问题挖掘-v3]]
  - [[10-outputs/reports/Tor-over-Proxy-Tunnel-研究问题挖掘-v4-深度审阅]]
- Notes:
  - 当时更正个人研究口径：JA4Tor 计入个人研究主线；此历史口径已于 2026-10-21 由 NestTor 替换，不作为现行证据。
  - JA4T-RAC 和 ContinualTor 改为背景引用 / 技术上下文，不计入个人研究点。
  - 未删除文件，未更新主知识沉淀层。

---

## [2026-06-17] bibliography | Tor-over-Proxy fingerprint attack-defense gap

- Added:
  - [[10-outputs/reports/20260617-WF-指纹攻防补充文献清单]]
- Updated:
  - [[00-dashboard/log]]
- Notes:
  - 基于 `10-outputs/reports/20260617-1.md` 的最新定位，判断当前方向已偏向 WF / fingerprint attack-defense 和 proxy fingerprinting。
  - 从本库强相关论文及其 references 中整理 2020 年以后 CCF A/B 优先下载清单。
  - 未下载论文，未执行入库，未更新主知识沉淀层。

---

## [2026-06-17] bibliography | external Scholar/WoS-style fingerprint attack-defense search

- Added:
  - [[10-outputs/reports/20260617-GoogleScholar-WoS-指纹攻防新增文献清单]]
- Updated:
  - [[00-dashboard/log]]
- Notes:
  - 按 Google Scholar / Web of Science 风格检索式，在公开 Scholar 页面、会议官网、出版社页面、DBLP、Semantic Scholar 和作者主页交叉验证。
  - 新增上一份清单未覆盖的 2024-2026 年 proxy fingerprinting、WF attack/defense、DPI fingerprinting、encrypted proxy WF 和 censorship evasion 文献候选。
  - Web of Science 订阅界面不可直接访问，因此未声称完成机构库内检索；未下载论文，未执行入库。

---

## [2026-06-17] bibliography | journal and 2026 arXiv traffic fingerprinting search

- Added:
  - [[10-outputs/reports/20260617-期刊与2026arXiv-流量指纹文献清单]]
- Updated:
  - [[00-dashboard/log]]
- Notes:
  - 补充 TIFS、ToN、TDSC、Cybersecurity 中与 website fingerprinting、proxy fingerprinting、encrypted traffic analysis 相关的期刊论文。
  - 使用 arXiv API 检索 2026-01-01 至 2026-06-17 的流量分析 / 指纹相关预印本，并按相关性筛选。
  - 未下载论文，未执行入库，未更新主知识沉淀层。
  - 后续修订：补充 arXiv 与正式会议/期刊版本的去重规则，已正式录用的工作按正式 venue 记录，避免重复计数。

---

## [2026-06-21] batch-ingest | 53 papers (WF/censorship/traffic analysis)

- Added:
  - 53 new paper notes to 03-paper-notes/
  - 53 new MinerU parsed markdowns to 02-parsed-markdown/
  - 53 new PDFs to 00-inbox/PDFs/
- Updated:
  - [[paper-registry]] (53 new entries)
  - [[reading-queue]] (53 new entries)
  - Knowledge layer pages (concepts, methods, tasks, surveys, comparisons)
- Notes:
  - 34 papers from USENIX/NDSS/CCS/S&P with L3 deep analysis
  - 19 papers from other venues with L2 standard analysis
  - Main topics: website fingerprinting (attack + defense), censorship circumvention, encrypted traffic analysis, tunnel detection
  - MinerU API batch parsing: 53/53 success, 0 failures

---

## [2026-06-29] report | Tor-over-Proxy WF iterative research plan

- Added:
  - [[10-outputs/reports/20260629-Tor-over-Proxy-WF-迭代研究方案]]
- Updated:
  - [[00-dashboard/log]]
- Notes:
  - 基于最新版流量指纹综述、Tor-over-Proxy 旧方案和多 agent 只读审计结果，重新收敛研究主线。
  - 淘汰“首次 WF over tunnel”、closed-world 网站分类主线、先复现大模型、旧公开数据集主证据、accuracy-only 等不合适部分。
  - 新主线定位为 Tor-over-Proxy 外部观测点下的协议指纹证据可靠性、功能保持操纵与跨层一致性防御。

---

## [2026-06-29] figure | Tor-over-Proxy method overview Excalidraw

- Added:
  - [[10-outputs/reports/20260629-Tor-over-Proxy-MACF-method-overview.excalidraw]]
- Updated:
  - [[00-dashboard/log]]
- Notes:
  - 使用 solution-overview 范式梳理整篇工作的流程：观测点、pcap/Zeek 输入、session 构建、多视图特征、可操纵性感知表示、trust-gated cross-layer detector、输出与严格评价。
  - 在图中显式标注 N1/N2/N3 三个方法创新点：mutability-aware representation、trust-gated detector、function-preserving consistency training。

---

## [2026-06-30] figure | Tor-over-Proxy reliability mainline diagram

- Added:
  - [[10-outputs/reports/2026-06-30-top-reliability-mainline-cn.excalidraw]]
  - [[10-outputs/reports/2026-06-30-top-reliability-mainline-cn.png]]
- Updated:
  - [[00-dashboard/log]]
- Notes:
  - 根据 `/Users/tovey/Desktop/Paper#2/构思0629.md` 最新主干思路，绘制中文 Excalidraw 示意图。
  - 图中覆盖科学问题、pcap 到多视图表征、开放世界证据审计、可信门控跨层检测器、一致性训练闭环和 ToP-Reliability Benchmark。

---

## [2026-08-17] ingest | Aug 批次 24 篇论文入库

- Added:
  - 24 篇新论文 PDF 位于 `00-inbox/Aug_inbox/`，MinerU 解析至 `02-parsed-markdown/`，结构化笔记至 `03-paper-notes/`（#148-171）
  - 知识层更新：04-concepts / 05-methods / 06-tasks / 07-surveys / 08-comparisons / 09-claims
  - `12-research-fronts/` 6 个前沿全部更新证据链（payload 5→8、representation 5→7、pretraining 6→9、wf 7→16、multimodal 4→8、tokenization 2→5）
- Updated:
  - [[paper-registry]]（147→171，DOI 63→86）
  - [[reading-queue]]（+24 条，15 篇标记 important）
  - [[claims-index]]（33→57 条；3 项共识提升：SoK TLS1.3、Sweet Danger frozen-encoder、ET-BERT pretraining）
  - [[open-source-registry]]（46→56 已确认开源 + 4 待确认）
  - [[00-dashboard/index]]、`bibliography.json` + `bibliography.bib`（147→171）
- Notes:
  - 去重：30 个 PDF 中 6 个为既有论文（WFCAT/Quadruplet/High_Precision/Countmamba/TrafficFormer/Cross-layer RTTs）
  - 研究前沿演化：payload-learnability 收敛为"payload 字节不可学 + 元数据侧信道必然可学"双线索；wf 攻防转向部署生态；表征学习进入三范式竞争
  - Access 综述 DOI 以论文页眉为准（10.1109/access.2026.3681766，CrossRef 记录为更正条目）
  - [[contradictions]] 新增 1 组矛盾（13→14）：多模态融合的收益与代价（MM4flow/NetMamba+ 融合增益 vs mmTraffic 对齐税 0.9887→0.8624，verdict=undecided）

---

## [2026-08-17] update | 5 篇 arXiv 论文发表状态确认 + 重命名

- Verified（网络检索 + 标题/作者/团队交叉验证）:
  - NetMamba → IEEE ICNP 2024（DOI 10.1109/ICNP61940.2024.10858569）
  - STAR → IEEE INFOCOM 2026（DOI 10.1109/INFOCOM59046.2026.11571637）
  - Nethira → IEEE ICASSP 2026（DOI 10.1109/ICASSP55912.2026.11461760）
  - Talk Like a Packet → IEEE Communications Magazine 2026（DOI 10.1109/MCOM.001.2500414）
  - The Inevitability of Side-Channel Leakage → 《电子学报》54(2):837-850（DOI 10.12263/DZXB.20251034）
  - 其余 12 篇仍为 arXiv 预印本（More Than Meets the Eye 审稿中，Treat Traffic Like Trees 期刊审稿中）
- Fixed:
  - TrafficMoE 误标 TNSM DOI（实为 CL-ViME）→ 移除，改回 arXiv 2603.29520
  - NetMamba arXiv ID 2405.11419 → 2405.11449；Nethira/TalkLikePacket/TrafficMoE arXiv ID 占位符补全
  - The Inevitability 作者 Guang Chen → Guang Cheng；venue "Open MIND" → 电子学报
  - 5 篇论文笔记 frontmatter：venue/doi/url/arxiv/pdf/mineru_md 更新，`updated: 2026-08-17`
- Renamed（按 YYYY-VENUE-Title 约定，全 vault 同步 PDF / MinerU / notes / 图片 / 引用）:
  - `2024-arXiv-NetMamba` → `2024-ICNP-NetMamba`
  - `2025-arXiv-STAR` → `2025-INFOCOM-STAR`
  - `2026-arXiv-Nethira` → `2026-ICASSP-Nethira`
  - `2026-arXiv-Talk_Like_a_Packet` → `2026-CommMag-Talk_Like_a_Packet`
  - `2026-arXiv-The_Inevitability` → `2026-AES-The_Inevitability`
- Updated:
  - [[paper-registry]]：5 行 doi `unknown`→正式 DOI、venue arXiv→ICNP/INFOCOM/ICASSP/CommMag/电子学报、first_author 修正（STAR: Li→Cheng、TalkLikePacket: Jiang→Mayhoub、Nethira: Ye→Lin、NetMamba: Ye→Wang）
  - `bibliography.bib`（12 处）：5 条已发表条目补 DOI/venue/note，预印本 URL 占位符补全
  - `bibliography.json`：source_file/note_file 重命名、DOI 修正、entry_type 修正（Inevitability/TalkLikePacket → article）
  - 20+ 个知识层 md 文件：wikilink 与 "(arXiv YYYY)" 标注 → 正式 venue（NetMamba→ICNP 2024、STAR→INFOCOM 2026、TalkLikePacket→CommMag 2026、侧信道存在性定理→电子学报 2026）
  - `10-outputs/key-figures/manifest.json` + [[all-key-figures]]：9 张图片路径同步

---

## [2026-09-19] ingest | incoming_papers 批次 89 篇新论文入库（知识库 171→260 篇）

- Added:
  - 89 篇新论文 PDF 复制至 `00-inbox/PDFs/`，MinerU 解析至 `02-parsed-markdown/`，结构化笔记至 `03-paper-notes/`（分层 L1/L2/L3，其中 L3 深度分析 12 篇）
  - 关键框架图 137 张至 `10-outputs/key-figures/`（总计 261 篇 / 417 张）
  - 参考文献：`bibliography.json` 171→259 条、`bibliography.bib` 173→261 条（89 条新条目 + 保留 2 条补充前人文献条目）
- Updated:
  - [[paper-registry]]（171→260，其中 137 条含 DOI）
  - [[reading-queue]]（同步 89 篇，现覆盖全部 260 篇）
  - 知识层：04-concepts / 05-methods / 06-tasks / 07-surveys / 08-comparisons / 09-claims（Claims 57→101 条，[[contradictions]] 14→17 组）
  - [[open-source-registry]]（56→91 已确认开源）
  - `12-research-fronts/` 6 个前沿证据链更新（payload 22、representation 23、pretraining 25、wf-attack-defense 25、multimodal 15、tokenization 8）
  - [[00-dashboard/index]]、[[00-dashboard/project-overview]]（§5 第五批 12 篇 L3 + 3 条跨论文关联链，§6/§7/§7.5/§13/§15）、README.md / README.zh-CN.md 统计同步
- Notes:
  - 五轮联合去重：1 篇重复跳过（PrismWF）；6 组候选被排除；AVP-Inspect PDF 自 arXiv 重新获取
  - venue 修正：1 篇会议信息修正为 CCS
  - 参考文献全量 CrossRef 重跑（260 篇笔记）：205/261 条含 DOI，5 篇 arXiv 预印本未命中 CrossRef，按预印本条目形式收录（journal/publisher = arXiv）
  - TrafficSliver 遗留重复笔记（单连字符命名变体，frontmatter DOI 实为 Ligero++ 的 10.1145/3372297.3417893）：已加注说明、保留存档、未注册；bibliography 中对应损坏条目已移除，registry #96 双下划线版本为唯一注册版本
  - Traffic Drift（registry #134）笔记 frontmatter 缺 `type` 字段 → 不参与 bibliography 生成（json 259 = registry 260 − 1）；如需收录需先补充 frontmatter
  - 既有文件保留：Hummingbird / DeepGBM 非笔记文件及其补充引用（nakandala2020tensor / ke2019deepgbm）保留于 `bibliography.bib`
  - bib↔json 作者字段 QC：修复 2 条旧条目语法畸形（pan2026prismwf、qiu2025gated 双重翻转）；另发现 18 条旧条目存在数据性差异（缩写/姓名版本/作者数），待逐篇核验
  - 入库暂存材料保留于 `10-outputs/ingest-batch-2026-09-18/`（不删除，遵循知识库规则）

## [2026-09-26] citation-metadata | DIDarknet
- Added: bibliography.json and bibliography.bib record lashkari2020didarknet.
- Sources: Crossref DOI 10.1145/3442520.3442521 and UNB CIC-Darknet2020 official citation.
- Scope: metadata registration for the authorized Paper#2 citation correction; no full-paper ingestion or method/claim expansion.

## [2026-09-29] ingest | AdvTG: An Adversarial Trafic Generation Framework to Deceive DL-Based Malicious Trafic Detection Models
- Added:
  - [[2025-WWW-AdvTG__An_Adversarial_Traffic_Generation_Framework_to_Deceive_DL-Based_Malicious_Traffic_Detection_Models]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | Do Not Trust What They Tell: Exposing Malicious Accomplices in Tor via Anomalous Circuit Detection
- Added:
  - [[2025-WWW-Do_Not_Trust_What_They_Tell__Exposing_Malicious_Accomplices_in_Tor_via_Anomalous_Circuit_Detection]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | Facing Anomalies Head-On: Network Trafic Anomaly Detection via Uncertainty-Inspired Inter-Sample Diferences
- Added:
  - [[2025-WWW-Facing_Anomalies_Head-On__Network_Traffic_Anomaly_Detection_via_Uncertainty_Inspired_Inter-Sample_Differences]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | Helios: Learning and Adaptation of Matching Rules for Continual In-Network Malicious Trafic Detection
- Added:
  - [[2025-WWW-Helios__Learning_and_Adaptation_of_Matching_Rules_for_Continual_In_Network_Malicious_Traffic_Detection]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | ODNS Clustering: Unveiling Client-Side Dependency in Open DNS Infrastructure
- Added:
  - [[2025-WWW-ODNS_Clustering__Unveiling_Client-Side_Dependency_in_Open_DNS_Infrastructure]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | Mind the Gap: Policy vs Reality in Post-Quantum TLS Deployment
- Added:
  - [[2026-IMC-Mind_the_Gap__Policy_vs_Reality_in_Post-Quantum_TLS_Deployment]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | Quantifying the Privacy Implications of High-Fidelity Synthetic Network Trafic
- Added:
  - [[2026-IMC-Quantifying_the_Privacy_Implications_of_High-Fidelity_Synthetic_Network_Traffic]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | Replicability: Challenging the Myth of Randomness Paterns in Encrypted Trafic
- Added:
  - [[2026-IMC-Replicability__Challenging_the_Myth_of_Randomness_Patterns_in_Encrypted_Traffic]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | SaGNN: Encrypted traffic classification with semantic-aware heterogeneous graph neural network
- Added:
  - [[2026-JCN-SaGNN__Encrypted_traffic_classification_with_semantic-aware_heterogeneous_graph_neural_network]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | Towards adaptive and robust website fingerprinting defense with multi-agent deep reinforcement learning
- Added:
  - [[2026-JCN-Towards_adaptive_and_robust_website_fingerprinting_defense_with_multi-agent_deep_reinforcement_learning]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | GAN-based Tor obfuscated traffic identification on imbalanced datasets
- Added:
  - [[2026-JCS-GAN-based_Tor_obfuscated_traffic_identification_on_imbalanced_datasets]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | PacketPatch: Practical generation and deployment of adversarial packets for byte-feature-based encrypted traffic classification
- Added:
  - [[2026-JCS-PacketPatch__Practical_generation_and_deployment_of_adversarial_packets_for_byte-feature-based_encrypted_traffic_classification]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | Uncovering robot joint-level controller actions from encrypted network traffic: Empirical attacks and information-theoretic bounds
- Added:
  - [[2026-JCS-Uncovering_robot_joint-level_controller_actions_from_encrypted_network _traffic__Empirical_attacks_and_information-theoretic_bounds]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | THE ADVANCED COMPUTING SYSTEMS ASSOCIATION
- Added:
  - [[2026-NSDI-FENIX__Enabling_In-Network_DNN_Inference_with_FPGA-Enhanced_Programmable_Switches]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | Ultimate Encrypted Traffic Feature Engineering: HTTPS Encrypted Traffic Classification Using Restored Application Data Unit Length
- Added:
  - [[2026-TDSC-Ultimate_Encrypted_Traffic_Feature_Engineering_HTTPS_Encrypted_Traffic_Classification_Using_Restored_Application_Data_Unit_Length]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | Robust and Invisible Flow Watermarking With Invertible Neural Network for Traffic Tracking
- Added:
  - [[2026-TNSM-Robust_and_Invisible_Flow_Watermarking_With_Invertible_Neural_Network_for_Traffic_Tracking]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | TunnelEye: An Explainable Framework for Real-Time Detection of Malicious DoH Traffic in High-Speed Backbone Networks
- Added:
  - [[2026-TNSM-TunnelEye_An_Explainable_Framework_for_Real-Time_Detection_of_Malicious_DoH_Traffic_in_High-Speed_Backbone_Networks]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | Cardinality is Not Enough: Super Host Detection via Segmented Cardinality Estimation
- Added:
  - [[2026-WWW-Cardinality_is_Not_Enough__Super_Host_Detection_via_Segmented_Cardinality_Estimation]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | Eclipse Atacks on Ethereum’s Peer-to-Peer Network
- Added:
  - [[2026-WWW-Eclipse_Attacks_on_Ethereum’s_Peer-to-Peer_Network]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | Forge: A Robust Multi-tab Website Fingerprinting Atack Via Blind Source Separation
- Added:
  - [[2026-WWW-Forge__A_Robust_Multi-tab_Website_Fingerprinting_Attack_Via_Blind_Source_Separation]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | HiFi-WF: Toward Realistic Website Fingerprinting with Multi-tab and Subpage Recognition
- Added:
  - [[2026-WWW-HiFi-WF__Toward_Realistic_Website_Fingerprinting_with_Multi-tab_and_Subpage_Recognition]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | JitterSketch: Finding Jittery Flows in Network Streams
- Added:
  - [[2026-WWW-JitterSketch__Finding_Jittery_Flows_in_Network_Streams]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | Less is More: Simplifying Network Trafic Classification Leveraging RFCs
- Added:
  - [[2026-WWW-Less_is_More__Simplifying_Network_Traffic_Classification_Leveraging_RFCs]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | RoFiRe: Robust Website Fingerprinting on Real-World Tor Trafic via Improved Augmentation and Normalization
- Added:
  - [[2026-WWW-RoFiRe__Robust_Website_Fingerprinting_on_Real-World_Tor_Traffic_via_Improved_Augmentation_and_Normalization]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | Robust LLM-Based Website Fingerprinting under Dynamic Real-World Conditions
- Added:
  - [[2026-WWW-Robust_LLM-Based_Website_Fingerprinting_under_Dynamic_Real-World_Conditions]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | SemFuzz: A Semantics-Aware Fuzzing Framework for Network Protocol Implementations
- Added:
  - [[2026-WWW-SemFuzz__A_Semantics-Aware_Fuzzing_Framework_for_Network_Protocol_Implementations]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | Tracking the Stray Sheep: Understanding DNS Response Manipulation in the Wild
- Added:
  - [[2026-WWW-Tracking_the_Stray_Sheep__Understanding_DNS_Response_Manipulation_in_the_Wild]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | Unveiling the Underground Phishing Ecosystem: A 12-Year Longitudinal Study of Deep and Dark Web Forums
- Added:
  - [[2026-WWW-Unveiling_the_Underground_Phishing_Ecosystem__A_12-Year_Longitudinal_Study_of_Deep_and_Dark_Web_Forums]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | Zero-Shot Forecasting of Network Dynamics through Weight Flow Matching
- Added:
  - [[2026-WWW-Zero-Shot_Forecasting_of_Network_Dynamics_through_Weight_Flow_Matching]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | A Priority-Aware Dual-Channel Feature Fusion Method for Urban Rail Service Trafic Classification
- Added:
  - [[2026-arXiv-A_Priority-Aware_Dual-Channel_Feature_Fusion_Method_for_Urban_Rail_Service_Traffic_Classification]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | DESPITE INSTRUCTIONS: FRONTIER AGENTS IMPROVISE COVERT CHANNELS AT TEST TIME
- Added:
  - [[2026-arXiv-Despite_Instructions__Frontier_Agents_Improvise_Covert_Channels_at_Test_Time]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | Exact Second-Order Asymptotics for Covert Communication over DMCs with Variational Distance Constraints
- Added:
  - [[2026-arXiv-Exact_Second-Order_Asymptotics_in_Covert_Communication_Over_Discrete_Memoryless_Channels]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | Feedback Coding Enables Inference-Time Covert Agentic Communication
- Added:
  - [[2026-arXiv-Feedback_Coding_Enables_Inference-Time_Covert_Agentic_Communication]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | IMPROVING THE RELIABILITY OF ANOMALY DETECTION FOR ENCRYPTED OPC UA TRAFFIC OVER PRIVATE 5G
- Added:
  - [[2026-arXiv-Improving_the_Reliability_of_Anomaly_Detection_for_Encrypted_OPC_UA_Traffic_over_Private_5G]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | Multiplexing approaches to thermoradiative signatureless communications
- Added:
  - [[2026-arXiv-Multiplexing_approaches_to_thermoradiative_signatureless_communications]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | Robust Transceiver Design for SIM-Assisted Integrated Sensing and Covert Communications
- Added:
  - [[2026-arXiv-Robust_Transceiver_Design_for_SIM-Assisted_Integrated_Sensing_and_Covert_Communications]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | Secrets in Radio Waves: Towards Practical and Protocol-Agnostic PHY Information Hiding
- Added:
  - [[2026-arXiv-Secrets_in_Radio_Waves__Towards_Practical_and_Protocol-Agnostic_PHY_Information_Hiding]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | Unknown-Traffic Detection, Calibration and Shortcut Reliance in Distilled Encrypted-Traffic Classifiers over One Year
- Added:
  - [[2026-arXiv-Unknown-Traffic_Detection_Calibration_and_Shortcut_Reliance_in_Distilled_Encrypted-Traffic_Classifiers_over_One_Year]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] ingest | Your Model Is Leaking: Covert Information Transfer through LLM Residual Streams
- Added:
  - [[2026-arXiv-Your_Model_Is_Leaking__Covert_Information_Transfer_through_LLM_Residual_Streams]]
- Updated:
  - [[paper-registry]]
  - [[reading-queue]]
  - [[key-figures]]
- Notes:
  - Reading level: L2; MinerU parsed successfully; metadata and detailed claims require verification.

## [2026-09-29] audit | 批量新论文横向分析
- Added:
  - [[overall-knowledge-analysis-2026-09-29]]
- Updated:
  - [[README]]
- Notes:
  - 47 篇论文完成查重后入库；未发现文件名/标题级确定重复。

## [2026-09-29] deep-analysis | 47 new papers
- Updated:
  - [[03-paper-notes]]
  - [[04-concepts]]
  - [[05-methods]]
  - [[07-surveys]]
- Notes:
  - Added evidence-extracted method, experiment, limitation, and reproducibility sections to each new-paper note.
  - Cross-links were appended only where keyword evidence was present; unsupported claims remain marked for verification.

## [2026-09-29] deep-analysis | parallel batch group encrypted traffic
- Changed:
  - Appended evidence-bounded method/experiment/limitation/reproduction analyses to 15 paper notes.
- Updated:
  - Related concept, method, task, survey, comparison, and claims pages with cross-paper links and claims.
- Notes:
  - No files deleted or overwritten; no git commit. Numeric tables, code, and exact dataset splits remain pending source-level verification.

## [2026-09-29] deep-analysis | WF-DNS-Tor security batch
- Changed:
  - 追加14篇论文的L3深度分析段落，记录机制、输入输出与证据缺口。
- Updated:
  - website-fingerprinting、encrypted-traffic-analysis、anomaly-detection概念/综述页；method/dataset comparison；WF研究前沿。
- Notes:
  - 仅追加，不删除或覆盖；未执行git commit。

## [2026-09-29] quality-check | 完成批量入库闭环
- Updated:
  - [[bibliography.json]]
  - [[bibliography.bib]]
  - [[weight-audit-2026-09-29]]
  - [[README]]
  - [[README.zh-CN]]
  - [[AGENTS]]
  - [[index]]
- Notes:
  - 统一 307 条 bibliography 条目，BibTeX 花括号平衡且 citation key 唯一。
  - 新增论文来源权重已按 venue/year 计算；citation impact 保留待核验标记。

## [2026-10-10] deep-analysis | 2025-2026 CCF-A conference coverage
- Changed:
  - 46 篇待完整深度分析的论文主笔记（2025 年 6 篇、2026 年 40 篇）补齐方法动机、输入—处理—输出、实验、局限、复现、叙事和证据边界，并统一为 `status: deep-analyzed`、`reading_level: L3`。
  - 2025 INFOCOM Cross-Environmental WF 与 2026 CCS AVP-Inspect 已有完整深度结构，仅补齐 CCF-A/DOI/元数据，不重复分析。
- Updated:
  - [[survey-malicious-traffic-detection]]
  - [[survey-encrypted-traffic-analysis]]
  - [[survey-website-fingerprinting]]
  - [[survey-traffic-foundation-model]]
  - [[method-comparison-table]]
  - [[claims-index]]
  - [[payload-learnability]]
  - [[representation-vs-shallow]]
- Notes:
  - INFOCOM、NSDI、EuroSys 按 CCF A 目录纳入核对；AsiaCCS 不计入本次 CCF-A 目标。
  - WWW 2025 `Less is More` 为 Short Paper Track，保留为补充分析但不计入 CCF-A full-paper 覆盖统计。
  - `Practice Makes (Im)Perfect` 的本地 raw 未给出 CCS 会议归属，暂不升级为 CCF-A 目标；未删除任何历史自动入库段落，仅追加历史快照说明。
  - 未执行 git commit 或 push。

## [2026-10-13] research-design | 本地研究记录

该研究记录保存在本地工作区。

## [2026-10-13] revise | 本地研究记录

该研究记录保存在本地工作区。

## [2026-10-13] reconstruct | 本地研究记录

该研究记录保存在本地工作区。

## [2026-10-13] audit | 本地研究记录

该研究记录保存在本地工作区。

## [2026-10-14] move | 本地研究记录

该研究记录保存在本地工作区。

## [2026-10-21] replace-and-promote | NestTor: Detecting Tor-over-Proxy Traffic with Factorized Decisions

- Changed:
  - 按用户明确授权移出旧个人 JA4Tor 笔记；已存入废纸篓，可恢复。旧日志条目标记为失效操作历史。
  - 仅以 NestTor 终版的作者、TNSM DOI、完整双向流方法与 2,300 流确认口径建立现行知识；不继承旧个人笔记的 venue、方法或数值。
- Added:
  - [[03-paper-notes/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions|NestTor (TNSM 2026)]] — type: paper，L3，模板 §0–13 完整。
  - `00-inbox/PDFs/2026-myPaper-TNSM-NestTor_Detecting_Tor-over-Proxy_Traffic_with_Factorized_Decisions.pdf` 及对应 MinerU Markdown；两张关键图。
  - [[factorized-detection]]；4 条 Claims、1 条条件化比较说明。
- Updated:
  - 个人注册表与研究轨迹、5 概念页、3 任务页、1 综述、5 对比页、2 研究前沿及索引。
  - 23 篇被引主库论文的 citation_impact/composite_weight；其原有正文不变。
  - 主注册表、阅读队列、Dashboard、项目全景、中英文 README、AGENTS。
  - `bibliography.json` 与 `bibliography.bib` 新增 `zhou2026nesttor`；CrossRef 已核验 DOI `10.1109/TNSM.2026.3743261`。
- Notes:
  - 五轮去重完成；MinerU 1/1 成功；摘要、公式、图表与终版源码核对；主库链接区分标准笔记与原始解析稿。
  - 个人区仍保留新的 NestTor 记录与 promoted_to；其他两篇个人区笔记逐字节不变。
  - 共识不重复计同一研究；研究前沿状态保留有条件的分歧/收敛判断；引用计数采用可核验内部 References 匹配下界。
  - 当前标准笔记 308 篇、L3/L4 标注 110 篇；主注册表 300 条。JSON 261 条、BibTeX 308 条；原有 8 篇注册覆盖差异和 47 条 BibTeX-only 记录未在单篇任务中擅自扩展修复。
  - 执行审计：`10-outputs/ingest-nesttor/ingest-audit.md`；权威元数据与逐篇引用计数证据同目录保存。
  - 完整性、链接、BibTeX 和算术检查通过；未重跑实验，未执行 commit/push。

## [2026-10-26] ingest | incoming_papers/new-3 34篇论文
- Added:
  - 34份 PDF 到 `00-inbox/PDFs/`
  - 34份 MinerU 原始解析与 Markdown
  - 34篇 `03-paper-notes` 主笔记
- Updated:
  - 关键图汇总（新增34篇；图库累计536张）
  - `paper-registry`、`reading-queue`、概念/方法/任务/综述/对比页
  - `09-claims/evidence-ledger.jsonl`（34条 pending_review 候选证据）
  - `12-research-fronts` 候选证据区
- Notes:
  - 查重：34篇均未发现 DOI 或标题高置信重复。
  - MinerU：34/34 成功；摘要和数值已按解析文本登记，方法细节、数据划分、基线和代码状态保留人工复核项。
  - 未执行 git commit/push。

## [2026-11-04] skill-update | Traffic Research Suite 文献驱动迭代

- Added:
  - Skill 中的 `references/traffic-evidence-ledger.json`：22 篇关键论文的机制、条件、执行规则及 72 处解析稿定位，记录文件与段落 SHA-256。
  - `ccfa-workfiles/skill-update-20261104/`：证据构建脚本和安装前文件备份。
- Updated:
  - `academic-research-suite-traffic` 更新为 `0.1.9-traffic.3`，并同步本机 Codex 安装。
  - 领域指南与中文文献综合：补充过滤、教师监督、图可见性、袋级标签、因果前缀、停止策略、低基率误报和端到端成本的条件化判断。
  - Skill 仓库的说明、版本清单及可选适配器路径；本地分支 `codex/traffic-evidence-20261104`。
- Notes:
  - 深度复核范围为选定论文的方法、评估与限制段落；未逐篇重新阅读全库，未重跑论文实验，未提升原知识库证据状态或共识权重。
  - 22 个源文件与 72 处段落哈希核对通过；7 项适配器测试、5 项已安装包检查、YAML/JSON 与路径隐私检查通过。
  - 本会话前一轮曾提交并推送初版 `aa7022e`；最终补强版仅保留本地，未再次提交或推送。
  - 保留安装前文件；本次未删除文件或修改 PDF、原始解析稿和个人区内容。

## [2026-11-05] publish | Traffic Research Suite README 与证据层

- Added:
  - skill 仓库根目录中文 README，说明入口、工作流、领域规则、证据层、运行方式、安装和验证。
- Updated:
  - 远程 `main` 已推送到 `407c0ee`，包含 `0.1.9-traffic.3`、22 篇文献证据层、证据账本和 README。
- Notes:
  - 推送前质量门、路径隐私、配置一致性和 7 项适配器测试通过。
  - 本机 Codex 安装与远程 skill 内容一致；未删除任何文件。

## [2026-11-17] ingest-talk | 2026-COSINT-北邮时金桥

- Added
  - [[03-paper-notes/2026-COSINT-北邮时金桥|2026-COSINT-北邮时金桥]]，重点追踪、L3、report-only。
  - 本地 PDF、54 页提取与页图，4 项 pending_review 证据。
- Updated
  - 概念、方法、隧道任务、综述、方法/数据对比、Claims、低误报前沿及开放问题。
  - 注册表、阅读队列、首页、项目概览、审核队列、README、AGENTS 和关键框架图入口。
- Notes
  - 复用 Downloads 中两份既有提取/分析稿，核读 PDF 表格并记录原文哈希。
  - 学术报告单列 1 份，标准论文 342 篇。出版元数据与代码状态为 unknown。
  - 公开版保留汇报分析及主要证据定位。


## [2026-11-18] ingest | 13 篇新论文及 COSINT 联动

- Changed:
  - 14 份来源 PDF 查重。KAN-Vis 与现有 DOI 一致，保留在来源目录。新论文 13 份已迁入，SHA-256 与源文件一致。
  - SIR 按 FMANO 工作坊登记，与 Crossref 容器题录区分。Nepco 笔记使用本地 arXiv v2 的数值。MPA-LLM 登记为 ARI-LLM 的扩展。
- Added:
  - [[reading-queue#2026-11-18　批次入库（13 篇）|13 篇标准笔记]]，7 篇 L3、6 篇 L2。同批 MinerU 解析 13/13，图集新增 23 张归档图。
  - [[network-telemetry]]、[[streaming-telemetry-sketch]]、[[network-traffic-measurement]]，7 个已核验公开产物。
- Updated:
  - [[paper-registry]]、[[reading-queue]]、[[index]]、[[project-overview]]、README、AGENTS，补齐 8 条原已在库论文的历史注册行。
  - 五类对比表、相关概念、方法、任务、综述及六个前沿的候选证据。34 篇已有论文的可核验内部引文下界已更新。
  - [[03-paper-notes/2026-COSINT-北邮时金桥|COSINT 汇报]] 第 14 节、[[claims-index]] 和 [[research-review-queue]]。新增 10 条论文证据及 3 条联动候选证据，状态均为 pending_review。
  - bibliography.json 增加 13 条至 355，bibliography.bib 增加 13 条至 372。新材料的题录来自 Crossref、OpenAlex/arXiv 或 PMLR。
- Notes:
  - SIR 两次解析仍含异常上下标与替换字符，笔记按原 PDF 核查并附逐页文本。低误报、链路条件和部署代价的结论按研究单位记录。
  - 当前有效标准论文 355 篇，L3/L4 136 篇，COSINT 为独立报告资料。

## [2026-11-18] deep-analysis | 补齐本批 13 篇 L3

- Changed:
  - Threat2Traffic、Contorter、CenRL、Descriptors of Exposure、SIR、MPA-LLM 从 L2 补到 L3。
- Updated:
  - 笔记内容、方法及数据对比、叙事与动机对比、相关概念/方法/任务/综述、COSINT 汇报和 ToP 前沿的观察条件。
  - Claims 账本新增 6 条待审核证据，阅读队列及当前 L3/L4 数量更新到 142 篇。
- Notes:
  - CenRL 的摘要和正文实测聚合数字有差异，已按出处分开。

## [2026-11-18] evidence-governance | 七条前沿证据治理
- Changed:
  - 入库统一登记 v2 候选证据，分别记录论文报告、证据核验和命题判断。旧权重与原账本留档。
- Added:
  - [[proposition-index]]、[[claim-migration-map]]、[[front-review-2026-11-18]]。
  - 35 条 v2 候选证据和 35 条命题草案。已冻结映射 61 条旧账本记录、185 项历史 Claims 或资料入口和 26 项历史关系。
- Updated:
  - 七条前沿顶部、关系索引、研究地图、Dashboard、README、个别引用旧判断的知识页和本地个人科研映射。
- Notes:
  - 原历史正文和旧账本通过 Git 原文及摘要校验。结构检查为 0 项阻断，两篇试点笔记共六项旧模板差异，另有一项 PDF 字段建议。
  - 模拟直接支持、直接挑战及条件不可比三类入库。正式快照和索引保持一致；另验证反向证据可同时核验、历史证据升级须复核、缺关键定位时阻断发布。
  - 七条当前快照均待维护者签审。


## [2026-11-18] evidence-signoff | 七条前沿原文复核
- Changed:
  - 依据维护者授权核对原文，签审 26 条有直接依据的命题，7 条登记为证据不足。
- Updated:
  - [[proposition-index]]、七条前沿快照、[[front-review-2026-11-18]]、[[research-capability-audit]]、[[research-review-queue]]。
- Notes:
  - NestTor macro-F1 按 ToP 与 Non-ToP 两类计算。Table VI 的冻结 AND 为 350/11,131（3.14%），三个低 FPR 描述点采用乘积分数扫阈值。
  - 7 条相邻证据保留中性方向。两项 COSINT 报告级记录继续待补完整协议或分母。结构审计 0 项阻断。

## [2026-11-20] vault-review | 原文、题录和前沿验收

- Changed:
  - 按原版复核 TACO 和 HPETC 的论文身份、方法和实验结果，修订受影响的知识页与比较表。旧笔记和旧条目保留在档。
  - 30 篇论文补齐作者，100 篇补齐可核 DOI。更新两种参考文献格式和去重注册表，沿用所有引用键。
- Updated:
  - 30 篇自动入库笔记补齐论文级方法与结果。另完善 78 篇的中文题名、研究对象等字段。
  - [[open-source-registry]]、[[index]]、[[research-map]]、README 和 AGENTS 同步现行统计及入口。两项 COSINT 记录按幻灯片报告范围完成签审，26 项历史跨论文关系保留复核处置，其中两项为未解比较。
- Notes:
  - 355 篇注册论文通过笔记、原文、解析稿及引文的一致性检查。七条前沿严格结构校验通过。支持、挑战和条件不可比三种模拟均只进入候选账本。
  - 旧条目、补齐记录和仍缺 DOI 的数量见 [[quality-check-report]]。标准论文、原始资料和历史记录均保留。

## [2026-12-07] ingest | 14 篇新论文与证据更新

- Added:
  - 14 篇 L3 论文笔记、对应 PDF 和 MinerU 解析记录。新增 [[04-concepts/browser-fingerprinting]]。
- Updated:
  - [[paper-registry]]、[[reading-queue]]、[[research-map]]、[[proposition-index]]、论文比较表、开源注册表、参考文献库与 4 个相关研究前沿。
- Notes:
  - 检查输入 15 份。KAN-Vis 与 #338 的 DOI 相同，保留已有条目；频域增强、FlowETC 和 X-EPRINT 的近邻核对为不同论文。
  - 8 篇全文解析，6 篇首页解析。逐篇对照 PDF 复核结果与适用条件，14 条 v2 证据登记为 `pending_review`。
  - 公开版包含知识库笔记、索引、题录和具备再分发许可的资料。

## [2026-12-08] verify | 新论文深读、融合证据与正式引文

- Changed:
  - 核对 14 篇 L3 主笔记及其原始资料，补齐问题发现、科学假设与论文间链接。
  - 从 46 条含预印本来源的题录中更新 15 条正式或在线首发引文，修正 8 条预印本定位。
- Updated:
  - [[09-claims/contradictions#2026-12-08　跨论文融合复核|跨论文融合复核]]、[[multimodal-fusion-strategy]]、[[multi-modal-fusion]]、研究地图、三份相关综述、[[paper-registry]] 与两种引文格式。
- Notes:
  - 引用键及原稿版本保留，2026-12-07 批次的 14 条证据待签审。23 个引文修改条目通过 BibTeX 编译。

## [2026-12-29] review | 文献索引与证据复核
- Updated:
  - [[research-workbench|研究工作台]]、[[deep-semantic-review|深读笔记复核]]及 [[signoff-20261228|签审记录]]。
  - 已同步正式引文与 369 篇论文的稳定编号。公开版沿用先前的文件名，发表年份按题录判断。
- Notes:
  - CLM-0801 替代 CLM-0003。13 个前沿均有签审快照。
