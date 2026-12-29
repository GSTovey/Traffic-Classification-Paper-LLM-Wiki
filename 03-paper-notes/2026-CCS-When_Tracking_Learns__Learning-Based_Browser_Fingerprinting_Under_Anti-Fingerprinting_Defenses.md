---
paper_id: TP-00363
type: paper
title_original: 'When Tracking Learns: Learning-Based Browser Fingerprinting Under Anti-Fingerprinting Defenses'
title_cn: 当跟踪可以学习：有浏览器指纹防护时的设备重识别评估
authors:
- Xu Lin
year: 2026
venue: CCS
doi: 10.1145/3830454.3846587
url: https://doi.org/10.1145/3830454.3846587
pdf: ''
mineru_md: ''
status: processed
reading_level: L3
research_area:
- 隐私防护下的浏览器设备重识别评估
task:
- 隐私防护下的浏览器设备重识别评估
method:
- 重复观测下的隐私剩余信号测量
dataset:
- 两轮众包浏览器数据
- 同设备回访与冷启动样本
- 浏览器防护组合的受控测试
code: unknown
relevance: high
source_access: local-vault
extraction_scope: title-page
created: '2026-12-07'
updated: '2026-12-08'
---

# When Tracking Learns: Learning-Based Browser Fingerprinting Under Anti-Fingerprinting Defenses

## 0. 论文基础信息

| 项目 | 内容 |
| --- | --- |
| 中文标题 | 当跟踪可以学习：有浏览器指纹防护时的设备重识别评估 |
| 作者 | Xu Lin |
| 发表 | CCS 2026 · ACM 正式版，CC BY 4.0 |
| 研究方向 | 隐私防护下的浏览器设备重识别评估 |
| 方法 | 重复观测下的隐私剩余信号测量 |
| 数据 | 两轮众包浏览器数据、同设备回访与冷启动样本、浏览器防护组合的受控测试 |
| 产物 | 见 §7 |
| PDF | [出版版本](https://doi.org/10.1145/3830454.3846587) |
| 解析稿 | 本地 MinerU 解析（首页题录及摘要，全文证据定位沿用 PDF） |

## 1. 一句话总结

> LearnedFP 在 Fig. 4 的匹配跨期对照及 1,022 设备图库上报告 Top-1 12.59%，DRAWNAPART 为 4.44%。

## 2. 摘要翻译

### 2.1 摘要原文出处

[出版版本](https://doi.org/10.1145/3830454.3846587)，PDF 第 1 页。 [出版题录](https://doi.org/10.1145/3830454.3846587)

### 2.2 中文摘要译述

作者将防护评价从单次输出是否稳定扩展到给定访问次数下的设备重识别。众包两轮数据用于区分时间漂移和新设备，实验室防护试验用于观察仍可学习的信号。两个场景的 Top-k 分母和任务不同。

## 3. 方法动机

浏览器输出变化并不自动消除设备特征，多次观测可能保留统计相似性。§3、§5–6 把是否仍可重识别放在匹配图库、可用观测和间隔可比的条件下评估。

### 3.4 问题发现路径

单次浏览器输出不稳定时，多次访问仍可能保留可辨识信息。§5 将其写成有参考图库的回访与冷启动对照，§6 再检查部署防护的观察范围。

### 3.5 科学假设形成

在相同图库和查询单位下，学习式估计有可能提高测试回访中的 Top-1。该提升能否外推到新设备、新浏览器版本和现实防护强度需要另外检验。

§5.3 的 Fig. 4 固定匹配图库比较 DRAWNAPART，Table 2 的 3303/3896 图库与随机基线用于规模对照，§6 的防护单元每配置五个实例。

## 4. 方法设计

| 输入 | 处理 | 输出 | 目的 |
| --- | --- | --- | --- |
| 众包设备访问或实验室防护实例 | 建立回访和冷启动的参考分组 | 独立评估队列 | 区分时间差和设备差 |
| 规定预算内的浏览器观察 | 比较学习式与既有识别模型的剩余信息 | 匿名化排序统计 | 核对防护下的可学性 |
| 不同防护、访问间隔和图库规模 | 测量 Top-k 及冷启动碰撞 | 适用范围与防护评估依据 | 避免把受控结果当作全人群率 |

### 机制与适用条件

学习式相似性以一批观测的统计结构评价身份可辨识性，固定匹配则更容易受页面或环境变化影响。原文的匹配样本对照、全样本库结果及防护实验规模各异。§8.2 指向一致的可读性控制和基于可学性的防护测试。

### 4.5 进一步复核

Q 次访问的观测成本和参考图库大小共同决定实际解释。主表在冷启动和跨期队列使用不同候选数，回访过滤也影响总体样本。重复采样时保留同设备身份级分组，防护收益同时看匹配准确率和未登记设备误链接。

## 5. 与其他方法对比

DRAWNAPART 是匹配场景对照，FingerprintJS 另衡量直接身份匹配与碰撞，FP-STALKER 用于纵向链接分析。各自使用原文规定的队列与图库。

## 6. 实验表现与优势

| 实验口径 | 说明 |
| --- | --- |
| 观测点 | 浏览器脚本可观察的画布输出与作者的众包访问标签。浏览器防护差异来自另设的实验室配置。 |
| 评价单位 | 浏览器设备访问及参考图库中的候选设备 |
| 可用输入 | 浏览器渲染观察、访问轮次和匹配身份参考，实验另测试 Web Audio。 |
| 划分与访问条件 | 训练和评估按设备/访问事件区分，分别检查跨轮回访、训练外设备和同轮冷启动。以匹配场景对照 DRAWNAPART，防护实验每配置仅五实例。 |
| 指标 | Top-k 设备重识别率、候选图库规模、跨轮漂移与冷启动碰撞 |

### 关键结果

| 条件 | 指标 | 作者报告 | 对照与说明 | 原文位置 |
| --- | --- | --- | --- | --- |
| 匹配的时间重识别，1,022 设备图库 | Top-1 | 12.59% | DRAWNAPART 4.44% | PDF 第 6 页，§5.3，Fig. 4 |
| 全可用跨期，图库 3,303，单样本 | Top-1 | 10.22%，1,233 个查询设备 | 随机 Top-1 0.030% | PDF 第 7 页，Table 2 |
| 全可用冷启动，图库 3,896，单样本 | Top-1 | 15.35%，593 个查询设备 | 随机 Top-1 0.026% | PDF 第 7 页，Table 2 |

### 局限性

浏览器和设备一致性过滤可能排除漂移最剧烈的回访，也可能保留外观相近的换机样本。实验室每防护配置只有五实例。Top-k 不是二分类 FPR，也不是 Firefox 测量中的人群唯一性。不同随机基准随图库规模变化。

## 7. 学习与应用

### 7.1 产物状态

当前证据下未确认可访问的复现产物。

### 7.2 复核与迁移

评估浏览器防护可同时做群组唯一性和经同意的纵向设备复访。固定设备分组、复访间隔和查询预算，设置从未登记设备的拒绝评估，报告可辨识率与错误链接率，避免部署规模差异主导结论。

## 8. 总结

同一防护下跨期识别和受控环境识别的差别，需要把时间变化、尚未入库设备和候选规模分别记录。

## 9. Obsidian 知识链接

- [[04-concepts/browser-fingerprinting]]
- [[04-concepts/website-fingerprinting-defense]]
- [[06-tasks/network-traffic-measurement]]
- [[07-surveys/survey-website-fingerprinting]]
- [[08-comparisons/method-comparison-table]]
- [[08-comparisons/dataset-comparison-table]]

### 9.6 跨论文关联

[[03-paper-notes/2026-CCS-Large-Scale_Measurement_and_Real-World_Mitigation_of_Web_Browser_Fingerprinting_in_the_Wild|Firefox 指纹防护测量]]、[[03-paper-notes/2026-TIFS-IPv6_Address_Correlation_Attacks_on_Encrypted_Traffic_via_Self-Supervised_Contrastive_Learning|6Falcon]]、[[03-paper-notes/2026-TON-Learning_Invariant_Website_Fingerprints_Across_Heterogeneous_Encrypted_Proxy_Environments|X-EPRINT]]。具体比较见 [[09-claims/contradictions#2026-12-08　跨论文融合复核|实验条件与交叉证据]]。

## 10. 证据记录

| 作者报告 | 实验条件 | 原文位置 | 证据 ID |
| --- | --- | --- | --- |
| Top-1 12.59%，DRAWNAPART 4.44% | 匹配的时间重识别，1,022 设备图库 | PDF 第 6 页，Fig. 4 | EV-20261207-0713 |

[[09-claims/proposition-index]] 的 `CLM-0713` 已于 2026-12-28 按原文条件签审。[[signoff-20261228|核验依据]]。

## 11. 原始资料链接

- [出版版本](https://doi.org/10.1145/3830454.3846587)
- 本地 MinerU 解析（首页题录及摘要，全文证据定位沿用 PDF）
- [DOI 题录](https://doi.org/10.1145/3830454.3846587)

解析范围为首页题录及摘要，全文证据定位沿用 PDF。

## 12. 后续问题

按参加者和系统大版本联合留出后，受控防护下的重识别能否外推到跨期人群？

## 13. 写作叙事与故事线分析

先指出把防护评价等同于单次输出扰动的缺口，再通过真实回访、规模变化和受控防护实验逐级回答学习式识别仍能看到什么。
