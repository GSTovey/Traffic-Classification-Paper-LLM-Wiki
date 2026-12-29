# 知识库质量检查任务

你是一名 Obsidian 论文知识库维护助手。请检查当前知识库是否存在结构、链接、内容或维护问题。

## 检查范围

请检查：

1. 目录结构是否完整；
2. 是否存在孤立论文笔记；
3. 论文笔记是否缺少 YAML frontmatter；
4. 论文笔记是否缺少 PDF 或 MinerU Markdown 链接；
5. 是否存在未更新的 index.md；
6. 是否存在未写入 log.md 的处理记录；
7. 是否存在重复论文笔记；
8. 是否存在概念页缺失；
9. 是否存在方法页缺失；
10. 是否存在任务页缺失；
11. 是否存在综述页长期未更新；
12. 是否存在 Claims 没有证据来源；
13. 是否存在 MinerU 抽取质量问题未标注；
14. 深度分析论文（CCF A/B 级或 reading_level ≥ L3）是否缺少 §3.4 问题发现路径；
15. 深度分析论文是否缺少 §3.5 科学假设形成；
16. 深度分析论文是否缺少 §13 全文叙事分析；
17. `08-comparisons/motivation-pattern-comparison.md` 是否超过 30 天未更新（有新深度论文入库但未加入对比表）；
18. `08-comparisons/narrative-pattern-comparison.md` 是否超过 30 天未更新。

## 输出格式

## 1. 总体结论

## 2. 发现的问题

| 问题 | 位置 | 严重程度 | 建议修复方式 |
|---|---|---|---|
|  |  | 高/中/低 |  |

## 3. 建议新增页面

## 4. 建议更新页面

## 5. 建议清理内容

## 6. 下一步操作建议

1.
2.
3.

## 7. 研究能力审计门禁

运行：

```bash
python3 scripts/research_capability_audit.py audit --all-fronts --write
```

问题分为阻断性错误、重要质量问题和非阻断性建议。脚本只生成审计报告和审核队列，不自动修改论文笔记、Claims、Research-front、方法页或个人研究页。

发布前运行 `validate --all-fronts`。结构通过后，由人工核实原文是否支持命题、可比性与独立性，再由维护者签审。

## 8. 全库复查

先只读执行 scripts/knowledge_index.py 与 scripts/research_capability_audit.py validate --all-fronts --strict。审查实验引用时对照 [[evidence-review-20261228]] 和 [[experiment-register]]，特别核对暂停项、表头、条件及同源反例。异常需定位到现行、历史或候选区，禁止自动签审。
